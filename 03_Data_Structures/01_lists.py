# Indexing, slicing, insert, pop, remove, sort, list comprehension
"""
Python List: Ordered, Mutable, duplicate value allow kore.
"""

# 1. Create, Indexing, Slicing
marks = [85, 92, 78, 90]
print(marks[0])      # 85  (index 0 theke shuru)
print(marks[-1])     # 90  (negative index: sesh theke)
print(marks[1:3])    # [92, 78]  (start include, stop exclude)
print(marks[::-1])   # [90, 78, 92, 85]  (ulta copy)

# 2. Update (mutable bole value change kora jay)
marks[2] = 80
print(marks)         # [85, 92, 80, 90]

# 3. Add kora
marks.append(95)           # sese ekta item
marks.insert(1, 70)        # index 1 e boshabe
marks.extend([60, 88])     # onno list er sob item jog korbe
print(marks)         # [85, 70, 92, 80, 90, 95, 60, 88]
# Note: append([60, 88]) dile puro list-ta EKTA item hishebe dhukto

# 4. Remove kora
marks.remove(70)           # value diye (prothom match; na thakle ValueError)
last = marks.pop()         # sesh item remove kore return kore -> 88
second = marks.pop(1)      # index diye -> 92
del marks[0]               # index/slice delete
print(marks, last, second)  # [80, 90, 95, 60] 88 92
# marks.clear() dile list khali hoye jay

# 5. Search kora
print(90 in marks)         # True
print(marks.index(95))     # 2  (position)
print(marks.count(90))     # 1  (koybar ache)

# 6. Sorting
print(sorted(marks))       # [60, 80, 90, 95]  (notun list, original same thake)
marks.sort(reverse=True)   # original list-i change hoy, return kore None
print(marks)               # [95, 90, 80, 60]
marks.reverse()            # order ulta kore
print(marks)               # [60, 80, 90, 95]

# 7. Built-in functions
print(len(marks), sum(marks), min(marks), max(marks))  # 4 325 60 95

# 8. Loop
for i, m in enumerate(marks, start=1):   # index + value eksathe
    print(i, m)

names = ["Rahim", "Karim"]
scores = [80, 90]
for n, s in zip(names, scores):          # duita list pashapashi
    print(n, s)

# 9. List comprehension
top_marks = [m for m in marks if m >= 90]                    # filter
result = ["Pass" if m >= 70 else "Fail" for m in marks]      # if-else
print(top_marks)   # [90, 95]
print(result)      # ['Fail', 'Pass', 'Pass', 'Pass']

# 10. Copy: khub common mistake
a = [1, 2, 3]
b = a            # copy na, eki list er arekta naam
c = a.copy()     # alada (shallow) copy
b.append(4)
print(a)         # [1, 2, 3, 4]
print(c)         # [1, 2, 3]

# 11. Nested list (2D)
matrix = [[1, 2], [3, 4]]
print(matrix[1][0])   # 3

# Shallow copy shudhu baire-r list copy kore; vitorer list share hoy
import copy
shallow = matrix.copy()
deep = copy.deepcopy(matrix)
matrix[0][0] = 99
print(shallow[0][0], deep[0][0])   # 99 1

# 12. Unpacking
first, *rest = [10, 20, 30]
print(first, rest)    # 10 [20, 30]