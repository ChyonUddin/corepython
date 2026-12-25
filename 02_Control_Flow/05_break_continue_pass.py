# Topic: Loop Control Statements (break, continue, pass)

for num in range(1, 8):
    if num == 3:
        continue  # ৩ স্কিপ করে পরের ধাপে যাবে
    if num == 6:
        break     # ৬ পেলে লুপ পুরোপুরি থেমে যাবে
    if num == 4:
        pass      # কোনো কাজ করবে না, শুধু কোড ব্লক খালি না রাখার জন্য
    print(num)
# Output: 1, 2, 4, 5
