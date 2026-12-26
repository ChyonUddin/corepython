"""
Operators: Arithmetic, Comparison, Logical এবং আরও কিছু
"""
a = 15
b = 4

# 1. Arithmetic
print(a + b, a - b, a * b)   # 19 11 60
print(a / b)                 # 3.75  (সবসময় float)
print(a // b)                # 3     (floor division)
print(a % b)                 # 3     (ভাগশেষ)
print(a ** b)                # 50625 (15 to the power 4)
print(-15 // 4, -15 % 4)     # -4 1  (floor নিচের দিকে যায়)

# 2. Comparison: ফলাফল সবসময় True/False
print(a == b, a != b)        # False True
print(a > b, a < b)          # True False
print(a >= 15, b <= 3)       # True False
print(10 < a < 20)           # True  (chaining)

# 3. Logical
print(a > b and b > 0)       # True  (দুইটাই True লাগবে)
print(a < b or b > 0)        # True  (একটা True হলেই হয়)
print(not a > b)             # False (উল্টা)

# Short-circuit: প্রথম অংশেই উত্তর জানা গেলে পরেরটা চলে না
x = 0
print(x != 0 and 10 / x > 1)   # False (ভাগ হয়ইনি, তাই error নাই)

# and / or আসলে একটা value রিটার্ন করে
print("" or "Guest")         # Guest
print("Arif" and "Hello")    # Hello

# 4. Assignment
n = 10
n += 5      # 15
n -= 3      # 12
n *= 2      # 24
n //= 5     # 4
print(n)    # 4

# 5. Membership আর Identity
print("a" in "Arif")         # False (case sensitive)
print(4 not in [1, 2, 3])    # True
p = [1, 2]
q = [1, 2]
print(p == q)                # True  (value একই)
print(p is q)                # False (object আলাদা)

# 6. Precedence: ** আগে, তারপর * / // %, তারপর + -
print(2 + 3 * 4 ** 2)        # 50
print((2 + 3) * 4)           # 20

# 7. বাস্তব ব্যবহার
num = 17
print("Even" if num % 2 == 0 else "Odd")   # Odd
print(num % 10, num // 10)                 # 7 1 (শেষ digit, বাকি অংশ)