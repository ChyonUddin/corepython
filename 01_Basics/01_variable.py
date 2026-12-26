# Topic: Variables and Data Types
"""
Variable: value-r ekta naam (reference).
Python dynamically typed, tai type age theke likhte hoy na.
"""

# 1. Basic data types
name = "Arif"          # str
age = 22               # int
cgpa = 3.75            # float
is_student = True      # bool (True/False, prothom letter capital)
address = None         # NoneType: ekhono kono value nai
print(type(name), type(age), type(cgpa), type(is_student), type(address))

# 2. Naming rules
my_name = "Arif"       # snake_case (Python er convention)
_count = 1             # underscore diye shuru kora jay
# 2name = "x"          # number diye shuru: SyntaxError
# class = 10           # keyword: SyntaxError
# Age ar age alada variable (case sensitive)

# 3. Multiple assignment
x, y, z = 1, 2, 3
a = b = 0
x, y = y, x            # swap
print(x, y, z, a, b)   # 2 1 3 0 0

# 4. Dynamic typing
value = 10
value = "ten"                 # eki naam, ekhon str
print(type(value).__name__)   # str

# 5. Type conversion (casting)
print(int("25") + 5)       # 30
print(float("3.5"))        # 3.5
print(str(22) + " years")  # 22 years
print(int(3.9))            # 3  (round na, dosomik kete dey)
print(bool(0), bool(""), bool([]), bool(None))   # False False False False
print(bool("False"))       # True  (khali na emon string)
# int("abc")               # ValueError
# "Age: " + 22             # TypeError: str ar int jog hoy na

# 6. input() sobsomoy str dey
# age = int(input("Age: "))

# 7. isinstance: type check
print(isinstance(age, int))   # True

# 8. f-string
print(f"{name} is {age} years old, CGPA {cgpa:.2f}")

# 9. Number operations
print(7 / 2, 7 // 2, 7 % 2, 7 ** 2)   # 3.5 3 1 49
print(0.1 + 0.2)                      # 0.30000000000000004 (float precision)

# 10. Mutable vs Immutable
# Immutable: int, float, bool, str, tuple, frozenset, NoneType
# Mutable:   list, set, dict
word = "Arif"
# word[0] = "a"            # TypeError
word = "a" + word[1:]      # notun string
print(word)                # arif