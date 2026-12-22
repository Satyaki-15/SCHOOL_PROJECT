# Python Calculator
# Created by Satyaki Debnath from Class 6B

history = []

num1 = float(input("What is the first number you want to calculate?\n"))
num2 = float(input("What is the second number you want to calculate?\n"))
opr = input(
    "What is the operation you want to do?\n\tadd, sub, mul, div?\n"
).strip().lower()

while opr != "quit":
    if opr == "add":
        result = num1 + num2
        print(result)
        print()
        history.append(f"{num1} + {num2} = {result}")
    elif opr == "sub":
        result = num1 - num2
        print(result)
        print()
        history.append(f"{num1} - {num2} = {result}")
    elif opr == "mul":
        result = num1 * num2
        print(result)
        print()
        history.append(f"{num1} × {num2} = {result}")
    elif opr == "div":
        if num2 != 0:
            result = num1 / num2
            print(result)
            print()
            history.append(f"{num1} ÷ {num2} = {result}")
        else:
            msg = "We can't divide by Zero! Python says it is a ZeroDivisionError."
            print(msg)
            print()
            history.append(f"{num1} ÷ {num2} = undefined")
    elif opr == "his":
        if history:
            for entry in history:
                print(entry)
        else:
            print("No history yet.")
        print()
    else:
        print("Invalid Operation\n")

    opr = input(
        "What is the operation you want to do?\n\tadd, sub, mul, div, "
        "(quit to exit, his to show history)?\n"
    ).strip().lower()

    if opr not in ("quit", "his"):
        num1 = float(input("What is the first number you want to calculate?\n"))
        num2 = float(input("What is the second number you want to calculate?\n"))

print("Thanks for using my program!")
