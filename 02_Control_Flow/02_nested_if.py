# Topic: Nested If Conditions
age = 20
has_nid = True

if age >= 18:
    if has_nid:
        print("You can vote.")
    else:
        print("You need an NID card to vote.")
else:
    print("You are under 18, cannot vote.")
