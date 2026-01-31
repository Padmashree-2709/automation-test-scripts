# Q1
def welcome():
    print("Welcome to Python")

# Q2
def greet(name):
    print("Hello", name)

# Q3
def add(a, b):
    return a + b

# Q4
def square(num):
    return num * num

# Q5
def check_even_odd(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

# Q6
def result(marks):
    return "Pass" if marks >= 35 else "Fail"

# Q7
def area_rectangle(l, w):
    return l * w

# Q8
def login(username, password):
    print("Login Success")


# Q15
try:
    print(10/0)
except ZeroDivisionError:
    print("Cannot divide by zero")

# Q16
try:
    num = int(input("Enter number: "))
except ValueError:
    print("Invalid input")

# Q17
try:
    open("nofile.txt")
except FileNotFoundError:
    print("File not found")

# Q18
try:
    a = int(input("Enter: "))
    b = int(input("Enter: "))
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid input")

# Q19
try:
    a = 10
    b = 2
    res = a/b
except ZeroDivisionError:
    print("Error")
else:
    print("Result:", res)

# Q20
try:
    print(5/1)
except:
    print("Error")
finally:
    print("Program finished")

# Q21
def divide(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Cannot divide by zero"

# Q22
def get_square():
    try:
        num = int(input("Enter number: "))
        return num * num
    except ValueError:
        return "Invalid input"

# Q24
def check_vote():
    try:
        age = int(input("Enter age: "))
        if age >= 18:
            print("Eligible to vote")
        else:
            print("Not eligible")
    except ValueError:
        print("Invalid age")

# Q26
def login_check(password):
    if password == "":
        raise ValueError("Password cannot be empty")
    print("Login success")

# Q28
def read_file():
    try:
        with open("data.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("File not found")

# Q29
def sum_list(lst):
    total = 0
    for i in lst:
        try:
            total += int(i)
        except ValueError:
            print("Skipping:", i)
    print("Total:", total)


# CALLING FUNCTIONS
welcome()
greet("Shree")
print(add(5,3))
print(square(4))
check_even_odd(7)
print(result(40))
print(area_rectangle(5,2))
login("admin","1234")
print(divide(10,0))
print(get_square())
check_vote()

try:
    login_check("")
except ValueError as e:
    print(e)

read_file()
sum_list([1,2,"a",4])
