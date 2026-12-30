# Python Crash Course - Part 01

This document covers the foundational concepts introduced in Part 01: displaying output, storing data in variables, checking data types, reading user input, writing comments, and combining these concepts in a short exercise.

---

## 1. Displaying Output with `print()`

Reference file: `Part 01/output.py`

`print()` is a built-in Python function used to display text, numbers, variables, or other data on the screen (console or terminal).

### Basic Usage

```python
print("Hello Kajal!")
```

**Output:**

```text
Hello Kajal!
```

### Printing Multiple Values and Newlines

You can pass multiple values to `print()` separated by commas. By default, Python separates comma-separated arguments with a space.

You can also use `\n` (newline escape sequence) inside a string to move the following text onto a new line.

```python
print("Name:", "Kajal", "\nAge:", 24)
```

**Output:**

```text
Name: Kajal 
Age: 24
```

---

## 2. Variables and Data Types

Reference file: `Part 01/variables.py`

A variable in Python is a named label or container that points to a value stored in your computer's memory. You create a variable by assigning a value to a name using the `=` operator.

### Common Basic Data Types

| Data Type | Description | Example |
| :--- | :--- | :--- |
| `str` | String (text enclosed in single or double quotes) | `"Kajal"` |
| `int` | Integer (whole number without a decimal point) | `24` |
| `float` | Floating-point number (number with a decimal point) | `8.54` |
| `bool` | Boolean (logical truth value: `True` or `False`) | `True` |

### Example

```python
name = "Kajal"
age = 24
cgpa = 8.54
isStudent = True

print("Name:", name, "\nAge:", age, "\nCGPA:", cgpa, "\nIs Student:", isStudent)
```

### Checking a Variable's Type with `type()`

Python provides the built-in `type()` function to inspect the data type of a value or variable.

```python
print(type(name))
print(type(age))
print(type(cgpa))
print(type(isStudent))
```

**Output:**

```text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

---

## 3. Reading User Input with `input()`

Reference file: `Part 01/input.py`

`input()` is a built-in function that pauses the program and waits for the user to type text into the console and press Enter.

The text passed inside `input(...)` is displayed as a prompt to the user.

### Example

```python
name = input("Enter your name: ")

print("Hello " + name)
```

### Key Points

- `input()` always returns the user's input as a string (`str`).
- The `+` operator between two strings performs **string concatenation**, joining them together into a single string.

**Sample Interaction:**

```text
Enter your name: Kajal
Hello Kajal
```

---

## 4. Writing Comments

Reference file: `Part 01/comments.py`

Comments are notes written inside the code that the Python interpreter completely ignores during execution. They are used to explain what the code does, clarify intent, or leave reminders for yourself and other developers.

### Types of Comments

1. **Single-line comments** start with `#`. Everything after `#` on that line is ignored.
2. **Multi-line strings / docstrings** can be written with triple quotes (`"""..."""` or `'''...'''`) to span multiple lines of documentation or notes.

### Example

```python
'''Comments in Python are notes written inside the code that the Python interpreter completely ignores during execution. It can be single-line (#comments) and multi-line ("""comments""")'''

# addition
a = 10
b = 20
sum = a + b

print(sum)
```

**Output:**

```text
30
```

---

## 5. Practice Exercise

Reference file: `Part 01/excercise.py`

This exercise combines `input()`, variables (`str`, `int`, `float`), string concatenation (`+`), newline formatting (`\n`), and `print()`.

### Code

```python
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
age = 24
height = 1.58

print("Full name: " + first_name + " " + last_name + "\nAge:", age, "\nHeight:", height)
```

### How It Works

1. `first_name` and `last_name` are collected from the user via `input()` as strings.
2. `age` (`int`) and `height` (`float`) are stored directly in variables.
3. `print()` combines string concatenation (`"Full name: " + first_name + " " + last_name`) with comma-separated arguments for numeric values (`age` and `height`), using `\n` to display each field on its own line.

**Sample Interaction:**

```text
Enter your first name: Kajal
Enter your last name: Mia
Full name: Kajal Mia
Age: 24 
Height: 1.58
```

---

## Summary

- Use `print()` to display output to the console.
- Store values in variables using `=`, and check their types (`str`, `int`, `float`, `bool`) with `type()`.
- Use `input()` to read text from the user, and `+` to concatenate strings.
- Use `#` for single-line comments and triple quotes (`"""..."""` or `'''...'''`) for multi-line notes.
