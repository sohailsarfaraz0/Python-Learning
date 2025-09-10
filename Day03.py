# * **Functions**:

#   * Defining (`def`), calling, returning values.
#   * Parameters (default, positional, keyword, `*args`, `**kwargs`).
# * **Conditionals**:

#   * `if`, `elif`, `else`.
#   * Nested conditions.
#   * Logical operators (`and`, `or`, `not`).

# 👉 Write 2–3 small examples for warm-up.
def greet(name):
    if not name:
        return "Hello, Guest!"
    elif isinstance(name, str):
        return f"Hello, {name}!"
    else:
        return "Invalid name!"
print(greet("Alice"))
print(greet(None))
print(greet(123))

#### **Part 2: Guided Practice (35 min)**

# Do short coding tasks:

# 1. **Even/Odd Checker**
#    Write a function that takes a number and prints whether it’s even or odd.

# 2. **Grading System**
#    Function that takes a score (0–100) and returns a grade (`A`, `B`, etc.) using `if-elif`.

# 3. **Simple Calculator**
#    Function with two numbers + operator (`+,-,*,/`) as arguments → return result.

# ---

def even_odd_checker(num):
    if num % 2 == 0:
        return f"{num} is Even"
    else:
        return f"{num} is Odd"
print(even_odd_checker(10))
print(even_odd_checker(7))

def grading_system(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'
print(grading_system(85))
print(grading_system(45))

def simple_calculator(num1, num2, operator):
    if operator == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero"
    elif operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    else:
        return "Invalid operator"
print(simple_calculator(10, 5, '+'))
print(simple_calculator(10, 0, '/'))
print(simple_calculator(10, 9, '*'))
print(simple_calculator(10, 5, '-'))

# #### **Part 3: Problem-Solving Practice (30 min)**

# Slightly bigger problems:

# 1. **Palindrome Checker**
#    Function that checks if a string is a palindrome (same forward/backward).

# 2. **Prime Number Checker**
#    Function that returns `True/False` if a number is prime.

# 3. **FizzBuzz** (classic)
#    Function that prints numbers from 1–50:

#    * If divisible by 3 → “Fizz”
#    * If divisible by 5 → “Buzz”
#    * If both → “FizzBuzz”

# ---
def palindrome_checker(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]
print(palindrome_checker("A man a plan a canal Panama"))

def prime_number_checker(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(prime_number_checker(123))
print(prime_number_checker(257))

fizzbuzz_output = []
def fizzbuzz():
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            fizzbuzz_output.append("FizzBuzz")
        elif i % 3 == 0:
            fizzbuzz_output.append("Fizz")
        elif i % 5 == 0:
            fizzbuzz_output.append("Buzz")
        else:
            fizzbuzz_output.append(str(i))
fizzbuzz()
print(fizzbuzz_output)

# * Write a function `is_leap_year(year)` using conditionals.
# * Then, another function `days_in_month(year, month)` that uses `is_leap_year` to return correct days.

def is_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False

def days_in_month(year, month):
    if month == 2:
        return 29 if is_leap_year(year) else 28
    elif month in [4, 6, 9, 11]:
        return 30
    return 31
print(is_leap_year(2020))  # True
print(is_leap_year(1900))  # False
print(days_in_month(2020, 2))  # 29
print(days_in_month(2021, 2))  # 28