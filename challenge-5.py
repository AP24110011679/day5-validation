full_name = "mahesh pamjula"
name_length = 0
for ch in full_name:
    if ch != " ":
        name_length = name_length + 1
L = name_length
PLI = L % 3
weights = [4, 28, 70, -2, 30, 55, 0]
very_light = []
normal_load = []
heavy_load = []
overload = []
invalid_entries = []
valid_count = 0
affected_count = 0
for weight in weights:
    if weight < 0:
        invalid_entries.append(weight)
    else:
        valid_count = valid_count + 1
        if weight <= 5:
            very_light.append(weight)
        elif weight <= 25:
            normal_load.append(weight)
        elif weight <= 60:
            heavy_load.append(weight)
        else:
            overload.append(weight)
if PLI == 0:
    for weight in overload:
        invalid_entries.append(weight)   
        affected_count = affected_count + 1
    overload = []
elif PLI == 1:
    for weight in very_light:
        affected_count = affected_count + 1
    very_light = []
elif PLI == 2:
    affected_count = len(very_light) + len(overload)
    very_light = []
    overload = []
print("length of full name(L):", L)
print("PLI:", PLI)
print("very_light:", very_light)
print("normal_load:", normal_load)
print("heavy_load:", heavy_load)
print("overload:", overload)
print("invalid_entries:", invalid_entries)
print("total valid weights:", valid_count)
print("affected values:", affected_count)
