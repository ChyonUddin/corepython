""" Temperature Converter

ইউজারের কাছ থেকে সেলসিয়াস (Celsius) তাপমাত্রা ইনপুট নিয়ে সেটিকে ফারেনহাইটে (Fahrenheit) রূপান্তর করে f-string দিয়ে প্রিন্ট করো। (সূত্র: F = (C * 9/5) + 32) """

user_input_celsius = int(input("Enter your celsius temparature: "))

fahrenheit = ((user_input_celsius * 9/5) + 32)
print(f"Fahrenheit: {fahrenheit:.2f}F")

"""
বিল স্প্লিটার (Bill Splitter): রেস্টুরেন্টের মোট বিল এবং মোট বন্ধুর সংখ্যা ইনপুট নাও। প্রত্যেকের ভাগে কত টাকা করে পড়বে তা দশমিকের পর ২ ঘর পর্যন্ত f-string দিয়ে দেখাও।
"""

total_bill = float(input("Enter your total bill: "))
num_friends = int(input("Enter your friends number: "))

each_have = total_bill/ num_friends
print(f"Each Have: {each_have:.2f}tk")

"""
সময় রূপান্তর (Time Converter): ইউজারের কাছ থেকে মোট সেকেন্ড (Seconds) ইনপুট নিয়ে সেটিকে কত মিনিট এবং কত সেকেন্ড হয় তা বের করো। (হিন্টস: // এবং % অপারেটর ব্যবহার করো)
"""

total_seconds = int(input("Enter total seconds: "))

minutes = total_seconds // 60
seconds = total_seconds % 60
print(f"Total minutes: {minutes}, seconds: {seconds}")

hours = total_seconds // 3600
remainning_seconds = total_seconds % 3600
minutes = remainning_seconds // 60
seconds = remainning_seconds % 60
print(f"Hours: {hours}, Minutes: { minutes},Seconds: {seconds}")