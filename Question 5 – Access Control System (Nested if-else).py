#Question 5 – Access Control System (Nested if-else)
user = input("Who are you? a staff or customer? : ")
if user == "staff":
    level = int(input("what is your access level? : "))
    if level >= 5:
        print("Access Granted")
    else:
        print("Access Denied: insufficient level")
else:
    print("Access denied: staff only")