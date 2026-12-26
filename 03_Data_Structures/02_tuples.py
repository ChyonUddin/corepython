# Immutability, packing & unpacking, count, index, when to use tuple vs list

coordinates = (23.8103, 90.4125)
lat, lon = coordinates    # Tuple unpacking
# coordinates[0] = 24.0   # TypeError: tuples cannot be modified after creation

"""
Python Tuple: Ordered, Immutable (create korar por change kora jay na),
duplicate value allow kore.
"""

# 1. Create
coordinates = (23.8103, 90.4125)
empty = ()
single = (5,)        # ek item er tuple e comma LAGBEI
not_tuple = (5)      # eta shudhu int
packed = 1, 2, 3     # bracket chara-o tuple (packing)
from_list = tuple([10, 20])
print(type(single).__name__, type(not_tuple).__name__)   # tuple int
print(packed, from_list, empty)   # (1, 2, 3) (10, 20) ()

# 2. Indexing, Slicing (list er motoi)
t = (10, 20, 30, 20, 40)
print(t[0], t[-1])   # 10 40
print(t[1:3])        # (20, 30)
print(t[::-1])       # (40, 20, 30, 20, 10)

# 3. Immutable: change korte gele error
try:
    coordinates[0] = 24.0
except TypeError as e:
    print("Error:", e)
# append, remove, sort: egulo tuple e nai

# "Change" korte chaile notun tuple banate hoy
new_t = t + (50,)
print(new_t)         # (10, 20, 30, 20, 40, 50)
print((1, 2) * 3)    # (1, 2, 1, 2, 1, 2)

# 4. Method matro duita
print(t.count(20))   # 2  (koybar ache)
print(t.index(30))   # 2  (position)

# 5. Built-in functions, search, loop
print(len(t), sum(t), min(t), max(t))   # 5 120 10 40
print(30 in t)       # True
print(sorted(t))     # [10, 20, 20, 30, 40]  (return kore LIST)
for x in coordinates:
    print(x)

# 6. Unpacking
lat, lon = coordinates
print(lat, lon)              # 23.8103 90.4125
first, *middle, last = t
print(first, middle, last)   # 10 [20, 30, 20] 40  (middle ekta list)

a, b = 1, 2
a, b = b, a          # temp variable chara swap
print(a, b)          # 2 1

# 7. Function theke multiple value return
def min_max(nums):
    return min(nums), max(nums)     # asole ekta tuple return hoy

low, high = min_max([4, 9, 1])
print(low, high)     # 1 9

# 8. Dictionary key hishebe (list diye hoy na)
places = {(23.8103, 90.4125): "Dhaka"}
print(places[coordinates])   # Dhaka

# 9. Common confusion: tuple er vitore list
mixed = (1, [2, 3])
mixed[1].append(4)   # kaj kore! tuple same list-kei dhore ache
print(mixed)         # (1, [2, 3, 4])
# mixed[1] = [9]     # TypeError: reference bodlano jay na
# Erokom tuple dictionary key hote pare na (unhashable)

# 10. Named tuple: index er bodole naam diye access
from collections import namedtuple
Point = namedtuple("Point", ["lat", "lon"])
p = Point(23.8103, 90.4125)
print(p.lat, p[1])   # 23.8103 90.4125

# List naki Tuple?
# Data change hobe      -> list  (e.g. shopping cart)
# Data fixed thakbe     -> tuple (e.g. coordinates, date)