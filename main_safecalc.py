
import safe_calc

print(safe_calc.safe_divide(10, 2))   # Output: 5.0
print(safe_calc.safe_divide(10, 0))   # Output: Division by zero is not allowed
print(safe_calc.safe_divide(10, "abc"))  # Output: Invalid input: Please enter numbers
