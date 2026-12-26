"""
For Loop: একটা sequence (range, list, string, dict) এর প্রতিটা item ধরে কাজ করা
"""

# 1. range(start, stop, step): stop বাদ যায়
for i in range(1, 6):
    print("Number:", i)          # 1 থেকে 5
print(list(range(5)))            # [0, 1, 2, 3, 4]
print(list(range(2, 11, 2)))     # [2, 4, 6, 8, 10]
print(list(range(5, 0, -1)))     # [5, 4, 3, 2, 1]

# 2. List
fruits = ["Mango", "Banana", "Litchi"]
for fruit in fruits:
    print("I like", fruit)

# 3. String আর Dictionary
for ch in "Git":
    print(ch)
ages = {"Arif": 22, "Nila": 21}
for name, age in ages.items():
    print(name, age)

# 4. enumerate: index + item
for i, fruit in enumerate(fruits, start=1):
    print(i, fruit)

# 5. zip: দুইটা list পাশাপাশি
prices = [120, 60, 200]
for fruit, price in zip(fruits, prices):
    print(f"{fruit}: {price} BDT")

# 6. Accumulate: যোগফল
total = 0
for i in range(1, 101):
    total += i
print(total)                     # 5050

# 7. break আর continue
for i in range(1, 10):
    if i == 3:
        continue                 # 3 skip
    if i == 6:
        break                    # loop বন্ধ
    print(i, end=" ")            # 1 2 4 5
print()

# 8. for-else: break না হলে else চলে (prime check)
num = 13
for d in range(2, int(num ** 0.5) + 1):
    if num % d == 0:
        print("Not prime")
        break
else:
    print("Prime")

# 9. Multiplication table
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

# 10. Loop চলার সময় সেই list থেকে remove কোরো না
nums = [1, 2, 4, 5]
odds = [x for x in nums if x % 2 != 0]   # নতুন list বানাও
print(odds)                      # [1, 5]