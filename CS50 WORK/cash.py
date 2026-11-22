from cs50 import get_float

# Get a positive change amount from the user
change = get_float("Change: ")
while change <= 0:
    change = get_float("Change: ")

# Convert dollars to cents
cents = int(change * 100)

# Calculate the number of each coin
quarters = cents // 25
cents -= quarters * 25

dimes = cents // 10
cents -= dimes * 10

nickels = cents // 5
cents -= nickels * 5

pennies = cents

# Sum the total number of coins
total_coins = quarters + dimes + nickels + pennies
print(total_coins)
