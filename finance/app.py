import os
from datetime import datetime
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""
    portfolio = db.execute(
        "SELECT symbol, SUM(shares) AS ShareBalance FROM history WHERE uid = ? GROUP BY symbol", session["user_id"])
    CashBalance = db.execute("SELECT cash FROM users WHERE id = ?", session["user_id"])[0]["cash"]
    total = 0.00
    for row in portfolio:
        print(f"Before filtering: {row['symbol']} - {row['ShareBalance']}")

    filtered_output = [row for row in portfolio if int(row["ShareBalance"]) > 0]

    for row in filtered_output:
        print(f"After filtering: {row['symbol']} - {row['ShareBalance']}")
        CheckPrice = lookup(row["symbol"])
        row["symbol"] = CheckPrice["symbol"]
        row["name"] = CheckPrice["name"]
        row["price"] = usd(CheckPrice["price"])
        row["shares"] = row["ShareBalance"]
        amount = CheckPrice["price"] * row["ShareBalance"]
        row["amount"] = usd(amount)
        total += amount

    GrandTotal = CashBalance + total
    return render_template("finance2.html", filtered_output=filtered_output, CashBalance=usd(CashBalance), GrandTotal=usd(GrandTotal))


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    if request.method == "POST":
        symbol = request.form.get("symbol")
        shares = request.form.get("shares")

        # Validate shares
        if not shares.isdigit() or int(shares) <= 0:
            return apology("must provide positive number of shares", 400)

        shares = int(shares)
        stock_data = lookup(symbol)
        if not stock_data:
            return apology("Invalid symbol", 400)

        t_type = "buy"
        now = datetime.now()
        amount = stock_data['price'] * shares
        CashBalance = db.execute("SELECT cash FROM users WHERE id = ?",
                                 session["user_id"])[0]["cash"]
        if amount > CashBalance:
            return apology("Insufficient funds", 400)

        db.execute("INSERT INTO history (uid, symbol, t_type, shares, amount, transaction_date) VALUES (?,?,?,?,?,?)",
                   session["user_id"], symbol.upper(), t_type, shares, stock_data['price'], now)
        CashBalance -= amount
        db.execute("UPDATE users SET cash = ? WHERE id = ?", CashBalance, session["user_id"])

        return redirect("/")
    else:
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    portfolio = db.execute("SELECT * FROM history WHERE uid = ?", session["user_id"])
    filtered_output = [row for row in portfolio]

    for row in filtered_output:
        CheckPrice = lookup(row["symbol"])
        row["symbol"] = CheckPrice["symbol"]
        row["name"] = CheckPrice["name"]
        row["price"] = usd(row["amount"])
        row["shares"] = row["shares"]
        row["transaction_date"] = row["transaction_date"]

    return render_template("history.html", filtered_output=filtered_output)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote"""
    if request.method == "POST":
        symbol = request.form.get("symbol")
        # Fetch stock data using an API
        stock_data = lookup(symbol)
        if stock_data:
            return render_template("quoted.html", stock=stock_data)
        else:
            return apology("Invalid symbol", 400)
    else:
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username:
            return apology("must provide username", 400)

        if not password:
            return apology("must provide password", 400)

        if request.form.get("password") != request.form.get("confirmation"):
            return apology("passwords must match", 400)

        existing_user = db.execute("SELECT * FROM users WHERE username = ?", username)
        if existing_user:
            return apology("username already taken", 400)

        hashed_password = generate_password_hash(password)
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", username, hashed_password)
        return redirect("/login")
    else:
        return render_template("register.html")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    if request.method == "POST":
        t_type = "sell"
        symbol = request.form.get("symbol")
        shares = int(request.form.get("shares")) * -1

        # Valid symbol
        if not symbol:
            return apology("Invalid symbol", 400)

        # Get Stock Price
        stock_data = lookup(symbol)

        if not stock_data:
            return apology("Invalid symbol", 400)

        # Shares must be greater than 0
        if int(request.form.get("shares")) <= 0:
            return apology("must provide shares", 400)
        now = datetime.now()
        amount = stock_data['price'] * int(request.form.get("shares"))

        # Check if user has enough shares to sell
        existing_shares = db.execute(
            "SELECT SUM(shares) FROM history WHERE uid = ? AND symbol = ? GROUP BY symbol", session["user_id"], symbol)
        if int(request.form.get("shares")) > existing_shares[0]["SUM(shares)"]:
            return apology("shares exceed available shares", 400)

        # Enter sale in history
        db.execute("INSERT INTO history (uid, symbol, t_type, shares, amount, transaction_date) VALUES (?,?,?,?,?,?)",
                   session["user_id"], symbol.upper(), t_type, shares, stock_data['price'], now)
        CashBalance = db.execute("SELECT cash FROM users WHERE id = ?",
                                 session["user_id"])[0]["cash"]
        CashBalance += amount
        db.execute("UPDATE users SET cash = ? WHERE id = ?", CashBalance, session["user_id"])

        return redirect("/")
    else:
        # Retrieve symbols owned by user
        symbols = db.execute(
            "SELECT DISTINCT symbol from history where uid = ?", session["user_id"])

        return render_template("sell.html", symbols=symbols)
