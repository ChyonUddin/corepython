"""
Type Casting: এক ডেটা টাইপ থেকে অন্য টাইপে রূপান্তর
Implicit: Python নিজে করে। Explicit: আমরা নিজে করি।
"""

# 1. Implicit casting
total = 10 + 2.5
print(total, type(total).__name__)   # 12.5 float
print(True + 5)                      # 6 (True = 1, False = 0)

# 2. int()
print(int("100") + 50)     # 150
print(int(55.99))          # 55  (দশমিক বাদ যায়)
print(int(-3.7))           # -3  (শূন্যের দিকে কাটে)
print(round(55.99))        # 56  (round চাইলে)
print(int(" 42 "))         # 42  (আশেপাশের space সমস্যা না)
print(int("1010", 2))      # 10  (binary থেকে)

# int("55.99") দিলে ValueError, আগে float করতে হবে
print(int(float("55.99")))   # 55

# 3. float(), str()
print(float("3.14"), float(5))   # 3.14 5.0
print("Price: " + str(55.99))    # Price: 55.99

# 4. bool()
print(bool(0), bool(""), bool([]), bool({}), bool(None))   # সব False
print(bool(-1), bool(" "), bool("False"))                  # সব True

# 5. Collection casting
nums = [1, 2, 2, 3]
print(tuple(nums))                  # (1, 2, 2, 3)
print(set(nums))                    # {1, 2, 3}
print(list("abc"))                  # ['a', 'b', 'c']
print(dict([("a", 1), ("b", 2)]))   # {'a': 1, 'b': 2}

# 6. ভুল input সামলানো
text = "abc"
try:
    number = int(text)
except ValueError:
    print(f"'{text}' কে সংখ্যা বানানো যায় না")

# 7. User input
# age = int(input("Age: "))
# a, b = map(int, input("দুইটা সংখ্যা: ").split())
a, b = map(int, "10 20".split())
print(a + b)   # 30