
# Module 01 — Variables and Data Types

## Learning Objectives

- Understand Python variables.
- Identify fundamental data types.
- Perform type conversions.
- Understand dynamic typing.
- Recognise truthy and falsy values.
- Use variables in reusable functions.

## Fundamental Data Types

| Data Type | Description | Example |
|---|---|---|
| int | Integer number | 25 |
| float | Floating-point number | 19.99 |
| str | Text | "Python" |
| bool | Boolean value | True |
| list | Ordered mutable collection | [1, 2, 3] |
| tuple | Ordered immutable collection | (1, 2) |
| dict | Key-value collection | {"name": "Alex"} |
| set | Collection of unique elements | {1, 2, 3} |
| NoneType | Absence of a value | None |

## Dynamic Typing

Python is dynamically typed. A variable does not require
an explicit type declaration.

    value = 10
    value = "Python"

The same variable can refer to objects of different types.

## Type Inspection

The type() function identifies the type of an object.

    type(25)
    type("Python")

## Type Conversion

Python provides built-in conversion functions:

- int()
- float()
- str()
- bool()

Invalid conversions may raise exceptions such as ValueError
or TypeError.

## Truthy and Falsy Values

Common falsy values:

- False
- None
- 0
- 0.0
- Empty strings
- Empty collections

Non-empty strings are truthy, including "False" and "0".

## Multiple Assignment

Python supports assigning multiple variables simultaneously.

    first, second = 10, 20
    first, second = second, first

## Software Engineering Considerations

- Use descriptive variable names.
- Avoid unnecessary type conversions.
- Validate external input.
- Understand the expected input and output types.
- Test normal cases, boundary cases and invalid inputs.
- Avoid using floating-point arithmetic for precise
  financial calculations without considering precision.

## Validation

This module includes 25 automated unit tests covering
data types, conversions, Boolean values, user profiles,
calculations and invalid input.

## Tools

- Python
- Unittest
- Visual Studio Code
- Git and GitHub
