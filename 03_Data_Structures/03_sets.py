# Unique items, add, remove, discard, union, intersection, difference

"""
Python Set: Unordered, Mutable, Unique (duplicate thake na).
Item gulo hashable hote hobe (number, string, tuple). List rakha jay na.
Unordered, tai print er order tomar kache alada ashte pare.
"""

# 1. Create
emails = ["a@gmail.com", "b@gmail.com", "a@gmail.com"]
unique_emails = set(emails)          # duplicate bad
print(len(unique_emails))            # 2

nums = {1, 2, 3, 2}
print(nums)                          # {1, 2, 3}
empty_set = set()                    # khali set
empty_dict = {}                      # eta set na, dict!
print(type(empty_set).__name__, type(empty_dict).__name__)   # set dict

# Set e index nai: nums[0] dile TypeError

# 2. Add
s = {1, 2, 3}
s.add(4)               # ekta item
s.update([5, 6])       # onek item
print(s)               # {1, 2, 3, 4, 5, 6}

# 3. Remove
s.remove(6)            # na thakle KeyError
s.discard(100)         # na thakle-o error nai
x = s.pop()            # je kono ekta item (kon-ta, seta dhore niyo na)
print(x, s)
# s.clear() dile khali

# 4. Set operations
python = {"Rahim", "Karim", "Sadia"}
java = {"Karim", "Nila"}

print(python | java)   # union: sobai            (.union)
print(python & java)   # intersection: dui jaygay (.intersection)
print(python - java)   # difference: shudhu python (.difference)
print(python ^ java)   # symmetric difference: je kono EKTA te ache

# 5. Subset, Superset, Disjoint
print({1, 2} <= {1, 2, 3})         # True  (subset)
print({1, 2, 3} >= {1, 2})         # True  (superset)
print({1, 2}.isdisjoint({3, 4}))   # True  (common kichu nai)

# 6. Fast search: list er cheye set e "in" sadharonoto onek fast
print("Karim" in java)             # True

# 7. Set comprehension
squares = {n * n for n in [-2, -1, 1, 2]}
print(squares)                     # {1, 4}

# 8. Duplicate bad diye order thik rakhte chaile
unique_ordered = list(dict.fromkeys(emails))
print(unique_ordered)              # ['a@gmail.com', 'b@gmail.com']

# 9. frozenset: immutable set (dictionary key hote pare)
fs = frozenset([1, 2])
roles = {fs: "admin"}
print(roles[frozenset([2, 1])])    # admin