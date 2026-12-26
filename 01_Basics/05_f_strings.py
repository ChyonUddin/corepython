"""
String Formatting using f-strings (Python 3.6+)
String এর আগে f দিলে {} এর ভিতরে variable বা expression লেখা যায়।
"""
product = "Laptop"
price = 65500.567
qty = 3

# 1. Basic
print(f"Product: {product}, Price: {price:.2f} BDT")   # 65500.57

# 2. Expression আর method
print(f"Total: {price * qty:.2f}")     # 196501.70
print(f"{product.upper()}")            # LAPTOP

# 3. Number formatting
print(f"{price:,.2f}")     # 65,500.57  (হাজারে comma)
print(f"{price:.0f}")      # 65501
print(f"{0.856:.1%}")      # 85.6%
print(f"{7:03d}")          # 007  (সামনে শূন্য)

# 4. Alignment (width 10)
print(f"|{product:<10}|")  # বামে
print(f"|{product:>10}|")  # ডানে
print(f"|{product:^10}|")  # মাঝে
print(f"{product:-^20}")   # -------Laptop-------

# 5. ছোট table
items = [("Laptop", 65500.567), ("Mouse", 450), ("Keyboard", 1200.5)]
for name, cost in items:
    print(f"{name:<10}{cost:>12,.2f}")

# 6. Debugging shortcut (Python 3.8+)
print(f"{qty=}")           # qty=3

# 7. Curly brace দেখাতে ডাবল করতে হয়
print(f"{{qty}} = {qty}")  # {qty} = 3

# 8. Dictionary (বাইরে " ভিতরে ')
student = {"name": "Arif"}
print(f"Name: {student['name']}")

# 9. Date
from datetime import date
d = date(2026, 12, 26)
print(f"{d:%d %B %Y}")     # 26 December 2026