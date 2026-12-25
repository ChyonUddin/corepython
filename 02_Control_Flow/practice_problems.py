
"""# ১. ইনপুট ভ্যালিডেশন ও সাধারণ লজিক (Basic Edge Cases)"""

"""
সঠিক বয়স ইনপুট নেওয়া (Valid Age Input): ইউজারের কাছ থেকে তার বয়স ইনপুট নাও। ইউজার যদি সংখ্যার বদলে টেক্সট ("abc") দেয় (ValueError), অথবা বয়স 0 বা তার কম কিংবা 120-এর বেশি দেয়, তবে এরর মেসেজ দেখিয়ে while লুপের মাধ্যমে আবার সঠিক ইনপুট চাও। সঠিক বয়স দিলে লুপ থামিয়ে প্রিন্ট করো।
"""
def valid_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            if 0 < age <= 120:
                return age
            else:
                print("Age must be in 1 to")
        except:
            print("Invalid input.")

# age = valid_age()
# print(type(age))

"""

Problem: PIN Login with 3 Attempt Limit

Write a while loop program that asks the user to enter a 4-digit numeric PIN (e.g., "1234"), handling all invalid edge cases without crashing.
• Edge Case 1 (Non-numeric input): If the user enters letters or symbols (like "12ab"), print "PIN must contain digits only" and do not count it as a failed login attempt (or decide whether it counts—try not counting invalid formats first).
• Edge Case 2 (Wrong length): If the number is not 4 digits long (like "12" or "12345"), print "PIN must be exactly 4 digits".
• Edge Case 3 (Attempt limit): Give the user a maximum of 3 wrong PIN attempts (e.g., entering "9999" when the secret PIN is "1234"). After 3 wrong attempts, lock the account and break the loop.
• Success: If the user enters the exact PIN "1234", print "Access Granted!" and break.
"""

def login():
    count = 0
    key = 1234
    while True:
        try:
            pin = input("Enter your 4-digit pin: ")
            pin_num = int(pin)
        except ValueError:
            print("invalid input, input must be integer.")
            continue
        
        if 0 > pin_num or len(pin) != 4:
            print("len must be 4")
            continue
        if key == pin_num:
            print("access grandted")
            break
        else:
            count += 1
            print(f"You have left {3 - count} attemp")
        if count == 3:
            print("you have reached your limit.")
            break

#login()

"""

Problem: ATM Cash Withdrawal with Edge Cases

Start with a fixed account balance of balance = 5000.0 (BDT). Write a while True loop that repeatedly asks the user how much money they want to withdraw (or type "exit" to quit).
• Edge Case 1 (Exit command): If the user types "exit" (or "EXIT" / " Exit "), print "Thank you for using the ATM." and break.
• Edge Case 2 (Non-numeric input): If the user types text like "abc", catch the ValueError, print "Invalid amount! Please enter a number.", and continue.
• Edge Case 3 (Zero or negative amount): If the amount is <= 0 (like 0 or -500), print "Withdrawal amount must be greater than 0." and continue.
• Edge Case 4 (Insufficient balance): If the amount is greater than balance, print "Insufficient balance!" and continue (let them try a smaller amount).
• Edge Case 5 (Multiples of 500): Real ATMs only dispense 500 or 1000 taka notes—check if amount % 500 != 0: and print "Amount must be a multiple of 500.", then continue.
• Success: Deduct amount from balance, print the remaining balance, and break (or keep looping until balance == 0 or "exit").
"""
def withdraawal(balance):
    
    while True:
        user_input = input("Enter your amount: ").strip()
        try:
            amount = float(user_input)
        except ValueError:
            print("Invalid input.")
            #continue
        if amount <= 0:
            print("Withdrawal amount must be greater then zero.")
            #continue
        elif amount > balance:
            print("Insufficient balance.")
            #continue
        elif amount % 500 != 0:
            print("amount must be a multiple of 500")
            #continue
        else :
            balance -=  amount
            print(f"your withdrawal money is {amount} and remainnig balance is {balance}")
            return balance

def main():
    balance = 90000
    print("""
    ==========Welcome to ATM BOOTH============
    Enter 1 to withdrawal money
    Enter exit to quit
    """)
    while True:
        user_input = input("Enter your choice: ").strip().lower()
        if user_input == '1':
            if balance == 0:
                print("your balance is 0")
            else:
                balance = withdraawal(balance)
        elif user_input == "exit":
            print("Thank you for using the ATM")
            break
        else:
            print("Invalid input.")
            continue
    
main()