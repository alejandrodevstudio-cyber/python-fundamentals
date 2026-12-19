"""Module 13: Comprehensions — Solutions."""


# Exercise 1: Create a list of squares from [1, 2, 3].
print([x*x for x in [1,2,3]])


# Exercise 2: Square only positive numbers from [-2, 0, 3].
print([x*x for x in [-2,0,3] if x>0])


# Exercise 3: Map each word in ["a", "abc"] to its length.
print({word:len(word) for word in ["a","abc"]})


# Exercise 4: Collect unique lowercase initials, ignoring empty words.
print({word[0].casefold() for word in ["Ada","alex","Bob",""] if word})


# Exercise 5: Flatten [[1, 2], [], [3]] by one level.
print([item for row in [[1,2],[],[3]] for item in row])
