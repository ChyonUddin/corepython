"""
Control Flow: if / elif / else
শর্ত (condition) অনুযায়ী কোন code চলবে তা ঠিক করা।
if, elif, else এর শেষে : দিতে হয়, ভিতরের code indent (4 space) করতে হয়।
"""

# 1. Grade system
marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:          # আগে ভুল input বাদ দিই
    print("Invalid marks")
elif marks >= 80:
    print("Grade: A+")
elif marks >= 70:                     # এখানে আসা মানে marks < 80
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
else:
    print("Grade: F (Fail)")

# উপর থেকে নিচে check হয়, প্রথম True টা চলে, বাকি সব বাদ।

# 2. if vs একাধিক if
n = 85
if n >= 60:
    print("Pass")          # চলে
if n >= 80:
    print("Excellent")     # এটাও চলে, কারণ আলাদা if

# 3. Logical operator
age, has_id = 20, True
if age >= 18 and has_id:
    print("Vote dite parbe")

# 4. Nested if
if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID anun")
else:
    print("Boyos kom")

# 5. Ternary (এক লাইনে)
result = "Pass" if marks >= 60 else "Fail"
print(result)

# 6. Truthy / Falsy
name = ""
if not name:               # খালি string মানে False
    print("Name dao")

# 7. in দিয়ে অনেক শর্ত ছোট করা
day = "Friday"
if day in ("Friday", "Saturday"):
    print("Weekend")
# ভুল: if day == "Friday" or "Saturday":  (সবসময় True)

# 8. match-case (Python 3.10+)
choice = 2
match choice:
    case 1:
        print("Add")
    case 2:
        print("Delete")
    case _:
        print("Unknown")

# 9. pass: এখন কিছু লিখব না
if marks == 100:
    pass