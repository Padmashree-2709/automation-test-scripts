
def average(a, b, c):
    try:
        # Try converting inputs to float
        a = float(a)
        b = float(b)
        c = float(c)
        return (a + b + c) / 3
    except ValueError:
        return "Error: All inputs must be numbers"
