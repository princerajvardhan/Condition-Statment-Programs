days = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")

num = int(input("Enter number (1-7): "))

if 1 <= num <= 7:
    print(days[num - 1])
else:
    print("Invalid number")
