"""Week 2 — Complete practice script.

Covers all four topics:
  1. Comprehensions
  2. Generators
  3. Decorators
  4. Context managers

Format: each section has runnable EXAMPLES followed by EXERCISES with TODOs.
Run the file as-is to see the examples work. Then fill in the TODOs and re-run.
"""

import math
import time
from contextlib import contextmanager
from functools import wraps


# ===============================================================
# SECTION 1: COMPREHENSIONS
# ===============================================================

print("\n" + "=" * 60)
print("SECTION 1: COMPREHENSIONS")
print("=" * 60)

# --- Examples ---

# List
squares = [n ** 2 for n in range(10)]
print("Squares:", squares)

# List with filter
even_squares = [n ** 2 for n in range(10) if n % 2 == 0]
print("Even squares:", even_squares)

# List with if-else inside expression
labels = ["pass" if n >= 60 else "fail" for n in [85, 42, 73]]
print("Labels:", labels)

# Set (unique items)
phrase = "electric machines"
vowels = {c for c in phrase if c in "aeiou"}
print("Unique vowels:", vowels)

# Dict
words = ["motor", "rotor", "stator"]
word_lengths = {w: len(w) for w in words}
print("Word lengths:", word_lengths)

# Dict from tuples
readings = [("battery", 12.6), ("usb", 5.0), ("rail_24v", 24.1)]
voltages = {name: v for name, v in readings}
print("Voltages:", voltages)

# Enumerate trick: index + value
cell_voltages = [3.72, 3.45, 3.81, 3.22, 3.67, 3.49, 3.91, 3.55]
weak_cells = [i + 1 for i, v in enumerate(cell_voltages) if v < 3.5]
print("Weak cells (1-indexed):", weak_cells)

# --- Exercises ---

print("\n--- Comprehension Exercises ---")

# Ex 1.1: Convert RPM list to angular velocity (omega = rpm * 2pi / 60)
rpms = [1200, 1800, 3600]
# TODO: build `omegas`
# print("Omegas:", omegas)

# Ex 1.2: Filter components dict to wattage > 100
components = {"led": 24, "compressor": 1500, "fan": 75, "heater": 800}
# TODO: build `high_power` dict
# print("High power:", high_power)

# Ex 1.3: From list of resistor values in ohms, build a list of
# strings formatted like "4.7kΩ" for values >= 1000, otherwise "470Ω"
resistors_ohms = [100, 470, 1000, 4700, 10000, 22, 220000]
# TODO: build `formatted` list
# Hint: use an if-else inside the expression
# Examples: 470 -> "470Ω", 4700 -> "4.7kΩ", 220000 -> "220.0kΩ"
# print("Formatted:", formatted)

# Ex 1.4: Flatten + dedupe nested list with set comprehension
sensor_runs = [["motor", "fan"], ["fan", "heater"], ["motor", "compressor"]]
# TODO: build `unique_components` set
# Hint: {item for sub in sensor_runs for item in sub}
# print("Unique components:", unique_components)


# ===============================================================
# SECTION 2: GENERATORS
# ===============================================================

print("\n" + "=" * 60)
print("SECTION 2: GENERATORS")
print("=" * 60)

# --- Examples ---

# Basic generator function with yield
def count_up_to(n):
    """Yield numbers 0 to n-1 one at a time."""
    i = 0
    while i < n:
        yield i
        i += 1


print("Counted up to 5:", list(count_up_to(5)))

# Generator pauses between yields — useful for unbounded sequences
def fibonacci():
    """Infinite generator of Fibonacci numbers."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


fib = fibonacci()
first_ten_fib = [next(fib) for _ in range(10)]
print("First 10 Fibonacci:", first_ten_fib)

# Generator expression (parentheses instead of brackets)
sum_of_squares = sum(n ** 2 for n in range(100))
print("Sum of squares 0-99:", sum_of_squares)

# Memory efficiency: this would be huge as a list
# but as a generator it's tiny
big_sum = sum(n for n in range(10_000_000))
print("Sum of 0 to 10M:", big_sum)

# --- Exercises ---

print("\n--- Generator Exercises ---")

# Ex 2.1: Write a generator that yields simulated voltage readings
# Each reading should be 12.0 + a small variation (use n / 100.0 as variation)
# Yield exactly `count` readings.
def voltage_readings(count):
    """Yield `count` simulated voltage readings near 12V."""
    # TODO: implement using yield
    pass


# Test it (uncomment after implementing):
# print("Voltage readings:", list(voltage_readings(5)))


# Ex 2.2: Write a generator that yields only even numbers from an iterable
def evens_only(iterable):
    """Yield only the even numbers from `iterable`."""
    # TODO: implement
    pass


# Test (uncomment after implementing):
# print("Evens from 0-9:", list(evens_only(range(10))))


# Ex 2.3: Generator pipeline — chain two generators
# Make `squares_of_evens` that yields the squares of just the even numbers
# from `range(10)`. Use evens_only and a generator expression.
# TODO: build `squares_of_evens` (a generator expression, not a list!)
# print("Squares of evens:", list(squares_of_evens))


# ===============================================================
# SECTION 3: DECORATORS
# ===============================================================

print("\n" + "=" * 60)
print("SECTION 3: DECORATORS")
print("=" * 60)

# --- Examples ---

# A decorator is a function that wraps another function to add behavior.

def log_calls(func):
    """Decorator that prints when a function is called and its result."""
    @wraps(func)  # preserves the original function's name/docstring
    def wrapper(*args, **kwargs):
        print(f"  Calling {func.__name__}({args}, {kwargs})")
        result = func(*args, **kwargs)
        print(f"  -> returned {result}")
        return result
    return wrapper


@log_calls
def add(a, b):
    return a + b


@log_calls
def multiply(a, b):
    return a * b


print("Decorator example:")
add(3, 4)
multiply(5, 6)

# Timer decorator — measures how long a function takes
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  {func.__name__} took {elapsed*1000:.3f} ms")
        return result
    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))


print("\nTimer example:")
slow_sum(1_000_000)

# --- Exercises ---

print("\n--- Decorator Exercises ---")

# Ex 3.1: Write a decorator `shout` that takes a function returning a string
# and uppercases the result before returning it.
def shout(func):
    # TODO: implement
    pass


# @shout
# def greet(name):
#     return f"hello, {name}"
#
# print("Shout:", greet("connor"))  # should print "HELLO, CONNOR"


# Ex 3.2: Write a decorator `repeat(times)` that runs the wrapped function
# `times` times and returns a list of all results.
# This is a "decorator with arguments" — needs an extra layer.
def repeat(times):
    # TODO: implement
    # Hint: this returns a decorator, which returns a wrapper.
    # Three layers of functions.
    pass


# @repeat(times=3)
# def roll_die():
#     import random
#     return random.randint(1, 6)
#
# print("Three rolls:", roll_die())


# ===============================================================
# SECTION 4: CONTEXT MANAGERS
# ===============================================================

print("\n" + "=" * 60)
print("SECTION 4: CONTEXT MANAGERS")
print("=" * 60)

# --- Examples ---

# Class-based context manager
class Timer:
    """Measure elapsed time within a `with` block."""

    def __enter__(self):
        self.start = time.perf_counter()
        return self  # value bound to `as` variable

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"  Block took {self.elapsed*1000:.3f} ms")
        # Returning None means: don't suppress exceptions


print("Class-based Timer:")
with Timer() as t:
    total = sum(range(1_000_000))


# Function-based context manager via @contextmanager
@contextmanager
def announce(label):
    """Print messages on enter and exit of a block."""
    print(f"  Entering: {label}")
    try:
        yield  # control passes to the `with` block
    finally:
        print(f"  Exiting: {label}")


print("\nFunction-based context manager:")
with announce("computation"):
    result = sum(n ** 2 for n in range(100))


# --- Exercises ---

print("\n--- Context Manager Exercises ---")

# Ex 4.1: Write a class-based context manager `Indent` that prints
# "  -> entering" on __enter__ and "  <- exiting" on __exit__.
class Indent:
    # TODO: implement __enter__ and __exit__
    pass


# Test (uncomment):
# with Indent():
#     print("  inside the block")


# Ex 4.2: Write a function-based context manager `temporary_value(d, key, value)`
# that:
#   - sets d[key] = value on enter
#   - restores the original value (or removes the key if it wasn't there) on exit
# Hint: use a sentinel like `_MISSING = object()` to detect "not present"
@contextmanager
def temporary_value(d, key, value):
    # TODO: implement using try/finally and yield
    pass


# Test (uncomment):
# settings = {"debug": False}
# with temporary_value(settings, "debug", True):
#     print("  inside block, debug =", settings["debug"])
# print("  outside block, debug =", settings["debug"])


# ===============================================================
# BONUS: PUTTING IT ALL TOGETHER
# ===============================================================

print("\n" + "=" * 60)
print("BONUS CHALLENGE")
print("=" * 60)

# Bonus: Build a data pipeline that combines all four concepts:
#
# 1. Use a generator to yield (cell_number, voltage) tuples from a list
# 2. Use a comprehension to filter to weak cells (< 3.5V)
# 3. Use a decorator to time the whole operation
# 4. Use a context manager to wrap the operation with announcements
#
# When done, run it and observe the timing + announcements + results.

# Sample data
pack_voltages = [3.72, 3.45, 3.81, 3.22, 3.67, 3.49, 3.91, 3.55,
                 3.61, 3.38, 3.74, 3.29, 3.59, 3.47, 3.66, 3.51]


def enumerate_cells(voltages):
    """Generator: yield (cell_number, voltage) starting at cell 1."""
    # TODO: implement
    pass


# TODO: write a function `find_weak_cells(voltages)` decorated with @timer
# that uses a comprehension over enumerate_cells() to return weak cells
# (cells below 3.5V).

# Then call it inside a `with announce("battery scan"):` block.

# Expected output sketch:
#   Entering: battery scan
#   find_weak_cells took X ms
#   Weak cells: [2, 4, 6, 10, 12, 14]
#   Exiting: battery scan