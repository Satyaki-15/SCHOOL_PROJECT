# Python Calculator

num1 = float(input("What is the first number you want to calculate?\n"))
num2 = float(input("What is the second number you want to calculate?\n"))
opr = input("What is the operation you want to do?\n\t add, sub, mul, div?\n")

history = []

while opr != "quit":
    if opr == "add":
        print(num1 + num2)
        print()
        history.append(f"{num1} + {num2} = {num1 + num2}")

    elif opr == "sub":
        print(num1 - num2)
        print()
        history.append(f"{num1} - {num2} = {num1 - num2}")

    elif opr == "mul":
        print(num1 * num2)
        print()
        history.append(f"{num1} × {num2} = {num1 * num2}")

    elif opr == "div":
        print(num1 / num2 if num2 != 0 else "We can't divide by Zero! Python says it is a ZeroDivisionError.")
        print()
        history.append(f"{num1} ÷ {num2} = {num1 / num2}")

    else:
        print("Invalid Operation")

    opr = input("What is the operation you want to do?\n\t add, sub, mul, div"
    "or (quit to exit and his to show the history) ?\n"
               ).strip().lower()

    if opr == "his":
        for entry in history:
            print(entry)
        continue

    print()

    num1 = float(input("What is the first number you want to calculate?\n"))
    num2 = float(input("What is the second number you want to calculate?\n"))
    

else:
    print("Thanks For using my program! #CREATED BY SATYAKI DEBNATH FROM CLASS 6B")
