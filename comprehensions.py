"""Week 2 — Python comprehensions practice.

Comprehensions: a concise way to build lists, sets, and dicts
by transforming/filtering an iterable in a single expression.

Mental model: read inside-out.
    [expression FOR item IN iterable IF condition]
                 ^^^ start here     ^^^ then this   ^^^ apply this
"""

# ---------------------------------------------------------------
# 1. List comprehensions
# ---------------------------------------------------------------

# Classic: square the numbers 0-9
squares = [n ** 2 for n in range(10)]
print("Squares:", squares)

# With a filter: only even squares
even_squares = [n ** 2 for n in range(10) if n % 2 == 0]
print("Even squares:", even_squares)

# String transformation
words = ["motor", "rotor", "stator", "inductor"]
upper_words = [w.upper() for w in words]
print("Upper:", upper_words)

# ---------------------------------------------------------------
# 2. Set comprehensions
# ---------------------------------------------------------------

# Build a set of unique vowels in a phrase
phrase = "electric machines and power electronics"
vowels = {char for char in phrase if char in "aeiou"}
print("Unique vowels:", vowels)
# ---------------------------------------------------------------
# 3. Dict comprehensions
# ---------------------------------------------------------------

# Map words to their lengths
word_lengths = {w: len(w) for w in words}
print("Word lengths", word_lengths)

# Invert a dict (swap keys and values)

original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print("Inverted:", inverted)

# --- Generator expression (sneak peek for next topic) ---
# Same syntax with () instead of [] — produces values lazily

sum_of_squares = sum(n ** 2 for n in range(10))
print("Sum of squares:", sum_of_squares)

# ===============================================================
# Part 2: Your turn (replace each TODO with a comprehension)
# ===============================================================

import math

# Exercise 1: Convert motor speeds in RPM to angular velocity in rad/s
# Formula: omega = rpm * 2 * pi / 60
rpms = [1200, 1800, 3600, 600, 2400]
omegas = [rpm * 2 * math.pi / 60 for rpm in rpms]
print("Omegas:", omegas)


# Exercise 2: Filter a dict of components by wattage (>100W only)
components = {
    "led_strip": 24,
    "compressor": 1500,
    "fan": 75,
    "heater": 800,
    "sensor": 0.5,
}

high_power = {k: v for k, v in components.items() if v > 100}
print("High power:", high_power)


# Exercise 3: From (component, voltage) tuples, build a dict
# mapping component -> voltage, only for voltages > 12V
readings = [
    ("battery", 12.6),
    ("alternator", 14.2),
    ("usb", 5.0),
    ("rail_24v", 24.1),
    ("logic_3v3", 3.3),
]

high_voltage = {component: voltage for component, voltage in readings if voltage > 12}
print("High voltage:", high_voltage)


# Exercise 4: Flatten a nested list and dedupe
# Build a set of all unique components across all sensor runs
sensor_runs = [
    ["motor", "fan", "led"],
    ["fan", "heater"],
    ["motor", "compressor"],
]
# TODO: use a set comprehension with a nested loop
# Hint: {item for sublist in sensor_runs for item in sublist}
unique_components = {component for BOM in sensor_runs for component in BOM}
print("Unique components:", unique_components)

cell_voltages = [3.72, 3.45, 3.81, 3.22, 3.67, 3.49, 3.91, 3.55]
# TODO: build `weak_cells` — a list of cell numbers (1-indexed) below 3.5V
# Expected output: [2, 4, 6]
# Then: print("Weak cells:", weak_cells)
weak_cells = [cell for cell, voltage in enumerate(cell_voltages, start=1) if voltage < 3.5]
print(weak_cells)

colors = ["black", "brown", "red", "orange", "yellow",
          "green", "blue", "violet", "grey", "white"]
# The digits are 0-9 and map to colors by index (black=0, brown=1, ...)

resistance_str = "4700"  # 4.7kΩ — digits are 4, 7, 0

# TODO: build `bands` — a dict mapping each unique digit in resistance_str
#       to its color
# Expected output: {4: 'yellow', 7: 'violet', 0: 'black'}
# Then: print("Bands:", bands)

bands = {int(num): colors[int(num)] for num in resistance_str}

print("Bands:", bands)