from calc_lib import calculate
print("Type calculator input in one line separated by spaces: ex. 3 + 5\nType 'quit' to exit.")

while True:
    user_input = input(">>> ")

    if user_input.lower().strip() == "quit":
        break

    try:
        num1, operator, num2 = user_input.split()
        num1 = float(num1)
        num2 = float(num2)

        try:
            result = calculate(num1, operator, num2)
        except ZeroDivisionError:
            print("Cannot divide by zero")
            continue

        print("\n" + str(result))

    except ValueError:
        print("Invalid input format. Must be number operator number")