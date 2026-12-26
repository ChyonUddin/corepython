"""
User Input and Output
input() দিয়ে ডেটা নিই, print() দিয়ে দেখাই।
input() সবসময় String রিটার্ন করে।
"""

# 1. Basic input
city = input("Tomar shohorer nam ki? ").strip()     # strip(): আশেপাশের space বাদ
birth_year = int(input("Jonmo sal koto? "))         # str -> int
height = float(input("Height (meter)? "))           # str -> float

print("City:", city)
print("Birth Year:", birth_year)

# 2. f-string (সবচেয়ে ব্যবহৃত)
print(f"{city} te thako, boyos pray {2026 - birth_year}")
print(f"Height: {height:.2f} m")        # দশমিকের পর ২ ঘর

# 3. sep আর end
print("2026", "12", "26", sep="-")      # 2026-12-26
print("Hello", end=" ")                 # নতুন লাইনে যাবে না
print("World")                          # Hello World

# 4. Escape characters
print("Line1\nLine2")       # \n নতুন লাইন
print("Name:\tArif")        # \t tab

# 5. এক লাইনে একাধিক input
a, b = map(int, input("Duita number (space diye): ").split())
print("Sum:", a + b)

# 6. List হিসেবে input
marks = list(map(int, input("Marks gulo: ").split()))
print(marks, "Total:", sum(marks))

# 7. ভুল input সামলানো
while True:
    try:
        age = int(input("Age: "))
        break
    except ValueError:
        print("Shudhu number dao!")
print("Age:", age)