"""Module 04: Loops — Solutions."""


# Exercise 1: Sum [3, 7, 9] using a for loop.
total = 0
for value in [3, 7, 9]:
    total += value
print(total)


# Exercise 2: Count even numbers in [1, 2, 4, 7].
count = 0
for value in [1, 2, 4, 7]:
    if value % 2 == 0:
        count += 1
print(count)


# Exercise 3: Count occurrences of letters in "banana".
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)


# Exercise 4: Print the multiplication table for 7, from 1 to 10.
for i in range(1, 11):
    print(7 * i)


# Exercise 5: Calculate 5 factorial using iteration.
result = 1
for i in range(2, 6):
    result *= i
print(result)
