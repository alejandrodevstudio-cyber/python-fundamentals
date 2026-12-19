"""Module 02: Operators And Expressions — Solutions."""


# Exercise 1: Print arithmetic results for 25 and 4.
a, b = 25, 4
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)


# Exercise 2: Check whether 38 is even.
print(38 % 2 == 0)


# Exercise 3: Check access for an adult with a ticket who is not banned.
age, ticket, banned = 22, True, False
print(age >= 18 and ticket and not banned)


# Exercise 4: Check membership and distinguish equality from identity.
languages = ["Python", "SQL"]
other = ["Python", "SQL"]
print("Python" in languages, "C++" not in languages)
print(languages == other, languages is other)


# Exercise 5: Apply a 20% discount and then 21% tax to 100.
price = 100 * (1 - 20 / 100) * (1 + 21 / 100)
print(f"{price:.2f}")
