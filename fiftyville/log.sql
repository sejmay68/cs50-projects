-- Keep a log of any SQL queries you execute as you solve the mystery.

$ sqlite3 fiftyville.db
SQLite version 3.40.1 2022-12-28 14:03:47
Enter ".help" for usage hints.
sqlite> .tables
airports              crime_scene_reports   people
atm_transactions      flights               phone_calls
bakery_security_logs  interviews
bank_accounts         passengers

SELECT description FROM crime_scene_reports WHERE month =  7 AND day = 28 AND street = 'Humphrey Street';
--crime took place at 10:15 AM at Humphrey Street BAKERY, three interviews

SELECT transcript FROM interviews WHERE month =  7 AND day = 28;
-- thief drove away in a car sometime between 10:15-10:25 AM Look for footage

SELECT b1.activity, b1.license_plate, p1.id, p1.name, p5.name,p1.passport_number, p2.caller, p2.receiver, p4.flight_id, a1.city, a2.city,
f1.hour, f1.minute FROM bakery_security_logs AS b1
JOIN people AS p1 on b1.license_plate = p1.license_plate
JOIN people AS p5 ON p5.phone_number = p2.receiver
JOIN phone_calls AS p2 ON p1.phone_number = p2.caller
JOIN passengers as p4 ON p4.passport_number = p1.passport_number
JOIN flights as f1 ON f1.id = p4.flight_id
JOIN airports as a1 ON a1.id = f1.origin_airport_id
JOIN airports as a2 ON a2.id = f1.destination_airport_id
WHERE b1.month =  7 AND b1.day = 28 AND b1.year= 2023 AND b1.hour = 10
AND b1.minute BETWEEN 15 AND 25 AND p2.duration < 60 AND p2.month =  7 AND p2.day = 28 AND p2.year= 2023
and p1.name in (select
--a3.transaction_type, a3.account_number, a3.amount, a3.atm_location, b3.person_id,
p3.name from atm_transactions as a3
join bank_accounts as b3 on a3.account_number = b3.account_number
join people as p3 on b3.person_id = p3.id
where a3.year = 2023 and a3.month = 7 and a3.day =28 and a3.atm_location like 'Legg%')
and f1.month = 7 and f1.day = 29 and f1. year = 2023
order by f1.hour, f1.minute;




and p1.passport_number in (select p5.passport_number from passengers as p5
join flights as f5 on f5.id = p5.flight_id
where f5.month = 7 and f5.day = 29 );


--Check the ATM on LEgett street on JULY 28 for transactions before 10:15 AM

--CHeck the earliest flight out of Fiftyvilled on july 29, (Accompliced likely purchased ticket on July 28th)
SELECT caller, receiver, duration from phone_calls WHERE month =  7 AND day = 28 AND duration <= 60;
SELECT a1.city as origin, a2.city as destination, f1.id, f1.hour, f1.minute FROM flights AS f1
JOIN airports as a1 on f1.origin_airport_id = a1.id
JOIN airports as a2 on f1.destination_airport_id = a2.id
WHERE f1.month =  7 AND f1.day = 28 AND f1.year = 2023
AND origin = 'Fiftyville'
Order by f1.hour, f1.minute;


-- Query atm transactions on july 28
select
--a3.transaction_type, a3.account_number, a3.amount, a3.atm_location, b3.person_id,
p2.name from atm_transactions as a3
join bank_accounts as b3 on a3.account_number = b3.account_number
join people as p2 on b3.person_id = p2.id
where a3.year = 2023 and a3.month = 7 and a3.day =28 and a3.atm_location like 'Legg%';



SELECT b1.activity, b1.license_plate, p1.id, p1.name, p1.passport_number FROM bakery_security_logs AS b1
JOIN people AS p1 on b1.license_plate = p1.license_plate

WHERE b1.month =  7 AND b1.day = 28 AND b1.year= 2023 AND b1.hour = 10
AND b1.minute BETWEEN 15 AND 25 AND p2.duration < 60


select * from phone_calls where caller = '(367) 555-5533';


select * from passengers as p5
join flights as f5 on f5.id = p5.flight_id
where f5.month = 7 and f5.day = 29 and p5.passport_number in (SELECT  p1.passport_number FROM bakery_security_logs AS b1
JOIN people AS p1 on b1.license_plate = p1.license_plate
JOIN phone_calls AS p2 ON p1.phone_number = p2.caller
WHERE b1.month =  7 AND b1.day = 28 AND b1.year= 2023 AND b1.hour = 10
AND b1.minute BETWEEN 15 AND 25 AND p2.duration < 60 AND p2.month =  7 AND p2.day = 28 AND p2.year= 2023
and p1.name in (select
--a3.transaction_type, a3.account_number, a3.amount, a3.atm_location, b3.person_id,
p3.name from atm_transactions as a3
join bank_accounts as b3 on a3.account_number = b3.account_number
join people as p3 on b3.person_id = p3.id
where a3.year = 2023 and a3.month = 7 and a3.day =28 and a3.atm_location like 'Legg%'));
