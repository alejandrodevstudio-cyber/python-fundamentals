"""Module 03: Conditional Statements — Solutions."""


# Exercise 1: Classify 85 as A/B/C/D/F using thresholds 90/80/70/60.
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")


# Exercise 2: Classify -8 as positive, negative or zero.
number = -8
if number > 0:
    print("positive")
elif number < 0:
    print("negative")
else:
    print("zero")


# Exercise 3: Validate an order of 4 items with 6 in stock.
quantity, stock = 4, 6
print(0 < quantity <= stock)


# Exercise 4: Calculate shipping: free from 50, otherwise 5.
total = 45
print(0 if total >= 50 else 5)


# Exercise 5: Determine whether 2024 is a Gregorian leap year.
year = 2024
print(year % 400 == 0 or (year % 4 == 0 and year % 100 != 0))
