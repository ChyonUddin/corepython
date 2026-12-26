"""
While Loop: condition যতক্ষণ True, ততক্ষণ চলে।
for: কয়বার চলবে জানা থাকলে। while: জানা না থাকলে।
"""

# 1. Basic: শুরু, condition, update
count = 1
while count <= 5:
    print("Count is:", count)
    count += 1          # এটা না দিলে infinite loop (থামাতে Ctrl+C)

# 2. Countdown
n = 3
while n > 0:
    print(n, end=" ")
    n -= 1
print("Go!")

# 3. Digit যোগফল
num = 1234
total = 0
while num > 0:
    total += num % 10   # শেষ digit নাও
    num //= 10          # শেষ digit ফেলে দাও
print(total)            # 10

# 4. সংখ্যা উল্টানো
num, rev = 1234, 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
print(rev)              # 4321

# 5. while True + break: PIN check, সর্বোচ্চ ৩ বার
attempts = 0
while True:
    pin = input("PIN: ")
    attempts += 1
    if pin == "1234":
        print("Welcome")
        break
    if attempts == 3:
        print("Card blocked")
        break
    print("Wrong PIN")

# 6. continue: আগে update করো, না হলে infinite loop
i = 0
while i < 5:
    i += 1
    if i == 3:
        continue
    print(i, end=" ")   # 1 2 4 5
print()

# 7. while-else: break ছাড়া শেষ হলে else চলে
k = 0
while k < 3:
    k += 1
else:
    print("Loop finished")

# 8. List খালি না হওয়া পর্যন্ত
tasks = ["code", "test", "commit"]
while tasks:
    print("Doing:", tasks.pop(0))


# ===== 9. Edge case handling + try-except =====

def read_int(prompt, low, high, max_tries=3):
    """low থেকে high এর মধ্যে int নেয়। না পারলে None দেয়।"""
    tries = 0
    while tries < max_tries:
        try:
            text = input(prompt).strip()
            if not text:                     # খালি input
                print("Kichu likho!")
            else:
                value = int(text)            # "abc", "2.5" হলে ValueError
                if low <= value <= high:
                    return value
                print(f"{low} theke {high} er moddhe dao")
        except ValueError:
            print("Shudhu purno number dao")
        except (EOFError, KeyboardInterrupt):   # Ctrl+D / Ctrl+C
            print("\nInput bondho kora holo")
            return None
        tries += 1
    print("Onek bar vul hoyeche")
    return None


n = read_int("Koyta number er average? ", 1, 100)

if n is not None:                # 0 valid হতে পারে, তাই is not None
    total = 0
    count = 0
    while count < n:
        value = read_int(f"Number {count + 1}: ", -1000, 1000)
        if value is None:
            break
        total += value
        count += 1

    try:
        print("Average:", total / count)
    except ZeroDivisionError:    # একটাও number না পেলে
        print("Kono number nai, average ber kora jabe na")