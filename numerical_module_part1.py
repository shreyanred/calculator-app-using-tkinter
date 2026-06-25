'''
# 3. Mathematical Functions:
A. Power and Logarithmic Functions
Use extensively in finance (compund interest) and data science (scaling features).
        math.exp(x): Returns e of x
        math.log(x, [base]): Returns the logarithm of x to the given base

B. Representation Functions:
Used for rounding and sign manipulation in UI/UX and billing interger.
math.ceil(x): Rounds x up to the nearest integer.
math.floor(x): Rounds x down to the nearest integer.
math.isclose(a, b: Checks if two values are close to each.

C. Trigonometric Functions:
Used in robobtics, game development and structural engineering.
math.sin(x), math.cos(x), math.tan(x): Standard trigonometric functions.
math.degree(x) / math.radians(x):conversion functions

Example:
Calculating the hypotenuse of a support beam in construction using the Pythagorean theorem:
'''

import math
def calculate_beam(width, height):
    length = math.hypot(width, height)

    angle_radians = math.atan2(height, width)
    angle_degrees = math.degrees(angle_radians)

    return round(length, 2), round(angle_degrees, 2)
length, angle = calculate_beam(3, 4)
print(f"Beam Length: {length}m, Angle with Ground: {angle} degrees")