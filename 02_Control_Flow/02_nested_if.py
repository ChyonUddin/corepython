# Topic: Nested If Conditions
age = 20
has_nid = True

if age >= 18:
    if has_nid:
        print("You can vote.")
    else:
        print("You need an NID card to vote.")
else:
    print("You are under 18, cannot vote.")

"""
Pattern Problems (Nested for loop)
বাইরের loop = কয়টা row
ভিতরের অংশ = প্রতি row তে কী কী থাকবে
range(1, n + 1) মানে 1 থেকে n. "*" * 3 মানে "***"
"""
n = 4

# 0. Nested loop এর মূল ধারণা
print("--- 0. Square")
for i in range(n):              # row
    for j in range(n):          # column
        print("*", end=" ")
    print()                     # row শেষ, নতুন লাইন

# 1. Right triangle: row i তে i টা star
print("--- 1. Right triangle")
for i in range(1, n + 1):
    print("*" * i)

# 2. Inverted triangle: n থেকে 1
print("--- 2. Inverted")
for i in range(n, 0, -1):
    print("*" * i)

# 3. Right aligned: space = n - i, star = i
print("--- 3. Right aligned")
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)

# 4. Pyramid: space = n - i, star = 2i - 1
print("--- 4. Pyramid")
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))

# 5. Diamond: pyramid + উল্টা pyramid
print("--- 5. Diamond")
for i in list(range(1, n + 1)) + list(range(n - 1, 0, -1)):
    print(" " * (n - i) + "*" * (2 * i - 1))

# 6. Hollow square: শুধু কিনারায় star
print("--- 6. Hollow square")
for i in range(n):
    for j in range(n):
        edge = i == 0 or i == n - 1 or j == 0 or j == n - 1
        print("*" if edge else " ", end="")
    print()

# 7. Number triangle
print("--- 7. Number triangle")
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# 8. Floyd's triangle: সংখ্যা চলতেই থাকে
print("--- 8. Floyd")
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()