def calculate(num1, operator, num2):
    """Perform a basic binary calculation and return the result.

    Raises:
        ZeroDivisionError: if operator is '/' and num2 == 0
        ValueError: if operator is not one of +, -, *, /
    """
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("division by zero")
        return num1 / num2
    raise ValueError("Invalid operator")
