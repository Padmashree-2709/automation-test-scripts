
def safe_divide(a, b):
    try:
        a = float(a)
        b = float(b)
        return a / b
    except ZeroDivisionError:
        return "Division by zero is not allowed"
    except ValueError:
        return "Invalid input: Please enter numbers"
    except Exception:
        return "Something went wrong"

