Objective
Count the length of the full name (excluding spaces).
Calculate PLI = Length % 3.
Classify weights into categories.
Apply changes based on PLI value.
Input
Full Name: mahesh pamjula
Weights: [4, 28, 70, -2, 30, 55, 0]
Process
Calculate length → L = 13
Compute → PLI = 13 % 3 = 1
Categorize weights:
very_light (≤5)
normal_load (≤25)
heavy_load (≤60)
overload (>60)
invalid_entries (<0)
If PLI == 1, remove very_light values and count them as affected.
Final Output
L = 13
PLI = 1
very_light = []
normal_load = []
heavy_load = [28, 30, 55]
overload = [70]
invalid_entries = [-2]
total valid weights = 6
affected values = 2
Concepts Used: loops, conditions, lists, modulus operator.
