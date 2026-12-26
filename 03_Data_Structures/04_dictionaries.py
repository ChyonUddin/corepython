# Key-value pairs, get(), keys(), values(), items(), update, nested dicts

"""
Python Dictionary: Key-Value pair, Mutable, insertion order mone rakhe.
Key unique ar hashable hote hoy; value jekono kichu.
"""

# 1. Create
student = {"name": "Rahim", "age": 21, "cgpa": 3.75}
other = dict(name="Karim", age=22)
pairs = dict([("a", 1), ("b", 2)])
print(other, pairs)     # {'name': 'Karim', 'age': 22} {'a': 1, 'b': 2}
# 2. Access
print(student["name"])                        # Rahim (key na thakle KeyError)
print(student.get("grade"))                   # None
print(student.get("grade", "Not Assigned"))   # default value
print("age" in student)                       # True (key check kore)

# 3. Add, Update
student["dept"] = "CSE"       # notun key -> add
student["age"] = 22           # ache -> update
student.update({"cgpa": 3.80, "city": "Dhaka"})   # eksathe onek
print(student)

# setdefault: key na thaklei shudhu boshay
student.setdefault("age", 99)       # age ache, change hobe na
student.setdefault("grade", "A")    # notun, add hobe
print(student["age"], student["grade"])   # 22 A

# 4. Remove
city = student.pop("city")          # remove kore value return
last = student.popitem()            # sesh pair
del student["dept"]
print(city, last)                   # Dhaka ('grade', 'A')
# student.clear() dile khali

# 5. keys, values, items
print(list(student.keys()))         # ['name', 'age', 'cgpa']
print(list(student.values()))       # ['Rahim', 22, 3.8]
for key, value in student.items():
    print(f"{key}: {value}")

# 6. Nested dictionary
students = {
    101: {"name": "Rahim", "marks": [80, 90]},
    102: {"name": "Karim", "marks": [70, 75]},
}
print(students[101]["name"])        # Rahim
print(students[102]["marks"][0])    # 70
print(students.get(103, {}).get("name", "Nai"))   # Nai (safe access)

# 7. Dictionary comprehension
avg = {s["name"]: sum(s["marks"]) / len(s["marks"]) for s in students.values()}
print(avg)                          # {'Rahim': 85.0, 'Karim': 72.5}

# 8. Counting: khub common use
count = {}
for ch in "banana":
    count[ch] = count.get(ch, 0) + 1
print(count)                        # {'b': 1, 'a': 3, 'n': 2}

# 9. Value diye sort
print(sorted(avg.items(), key=lambda item: item[1]))

# 10. Merge (Python 3.9+)
defaults = {"theme": "light", "lang": "en"}
user = {"theme": "dark"}
print(defaults | user)    # {'theme': 'dark', 'lang': 'en'} (danpasher ta jite)


# Dynamically mane data age theke code e lekha thakbe na, program cholar somoy (user input ba onno data theke) dictionary toiri hobe. Mul formula ekta:

#python
#students[roll] = {...}   # variable diye notun key, value e notun dictionary
#1. User input diye
#python
students = {}                                  # khali almari

n = int(input("Koyjon student? "))

for _ in range(n):
    roll = int(input("Roll: "))
    name = input("Name: ")
    age = int(input("Age: "))

    students[roll] = {"name": name, "age": age}   # ekhane toiri hocche

print(students)

#2 jon er data dile output hobe emon:

{101: {'name': 'Rahim', 'age': 21}, 102: {'name': 'Karim', 'age': 22}}


# =============================================

# 2. Vitorer key-o dynamic

# Koyta subject seta-o jodi age na jano:

# python
results = {}

while True:
    name = input("Name (sesh korte Enter): ")
    if not name:
        break
    subject = input("Subject: ")
    mark = int(input("Mark: "))

    if name not in results:
        results[name] = {}          # prothom bar hole vitorer dict banao

    results[name][subject] = mark

print(results)
# {'Rahim': {'Math': 80, 'English': 75}}

# if wala duita line ar nicher assignment eksathe ek line e-o lekha jay:

# python
# results.setdefault(name, {})[subject] = mark

# setdefault mane: name thakle tar dictionary-ta dao, na thakle {} boshiye seta dao.

# Prothom example-ta nijer machine e run kore dekho, tarpor ekta "cgpa" field jog korar chesta koro.