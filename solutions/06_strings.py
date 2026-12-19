"""Module 06: Strings — Solutions."""


# Exercise 1: Normalize whitespace and case in "  Hello   WORLD  ".
text = "  Hello   WORLD  "
print(" ".join(text.split()).casefold())


# Exercise 2: Reverse the string "Python".
print("Python"[::-1])


# Exercise 3: Check whether "Never odd or even" is a palindrome, ignoring spaces and case.
text = "Never odd or even"
cleaned = "".join(text.casefold().split())
print(cleaned == cleaned[::-1])


# Exercise 4: Count whitespace-separated words in "Python is fun".
print(len("Python is fun".split()))


# Exercise 5: Count each character in "banana".
counts = {}
for char in "banana":
    counts[char] = counts.get(char, 0) + 1
print(counts)
