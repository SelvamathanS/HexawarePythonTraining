#1: Declare and Display values
empid = 101
name = "Ajay"
age = 25
salary = 50000
empstatus = "Active"

print("Employee ID:", empid )
print("Employee Name:", name)
print("Employee Age:", age)
print("Employee Salary:", salary)
print("Employee Status:", empstatus)

#2 Add 2 numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
sum = a + b
print("The sum of", a, "and", b, "is:", sum)

#3: name - upper, lower, length
name = input("Enter your name: ")
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())
print("Length of name:", len(name))

#4: list
a =['apple', 'banana', 'cherry', 'grapes', 'orange']
print("First fruit:", a[0] )
print("Last fruit:", a[-1] )

#5: tuple
a= (1,2,3,4,5)
print("length of tuple:", len(a))
print("Minimum val in tuple", min(a))
print("Maximum val in tuple", max(a))

#6: operators:
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
def operation(a,b):
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)
    print("Modulus:", a % b)
operation(a,b)

#7: area, perimeter of rectangle
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))
area = length * width
perimeter = 2 * (length + width)
print("Area of rectangle:", area)
print("Perimeter of rectangle:", perimeter)

#8: Total Bill:
price = float(input("Enter price of item: "))
quantity = int(input("Enter quantity of item: "))
total_bill = price * quantity
print("Total bill amount:", total_bill)

#9: available in list
li = ['apple', 'banana', 'cherry', 'grapes', 'orange']
ch = input("Enter fruit name to check availability: ")
if (ch.lower() or ch.upper()) in li:
    print(ch, "is available in the list.")
else:
    print(ch, "is not available in the list.")

#10:perform bitwise:
a = 10
b = 4
print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)

#11: number operations:
a = int(input("Enter a number: "))
if a==0:
    print("The number is zero.")
elif a>0:
    print("The number is positive.")
else:
    print("The number is negative.")

#12: check even or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(num, "is an even number.")
else:
    print(num, "is an odd number.")

#13: largest of 3 numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if (a >= b) and (a >= c):
    largest = a
elif (b >= a) and (b >= c):
    largest = b
else:
    largest = c
print("The largest number is:", largest)

#14: vote eligible"
a = int(input("Enter your age: "))
if a >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

#15: marks:
marks = float(input("Enter the student's marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid input. Please enter marks between 0 and 100.")
elif marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")

#16: validate username, pass:
valid_username = "admin_user"
valid_password = "Password@123"

username = input("Enter your username: ")
password = input("Enter your password: ")

if username == valid_username:
    if password == valid_password:
        print("Login successful! Welcome,", username)
    else:
        print("Error: Incorrect password.")
else:
    print("Error: Username not found.")

#17: Calculator with match case:
def calculator():
    while True:
        print("\n--- Calculator ---")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = int(input("Enter your choice : "))

        if choice == 5:
            print("Exiting... Goodbye!")
            break

        if choice in [1,2,3,4]:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            match choice:
                case 1:
                    print(f"Result: {num1} + {num2} = {num1 + num2}")
                case 2:
                    print(f"Result: {num1} - {num2} = {num1 - num2}")
                case 3:
                    print(f"Result: {num1} * {num2} = {num1 * num2}")
                case 4:
                    if num2 == 0:
                        print("Error: Division by zero is not allowed.")
                    else:
                        print(f"Result: {num1} / {num2} = {num1 / num2}")
        else:
            print("Invalid choice!...")

calculator()

#18: for loop:
print (i for i in range(1,101))

#19: while loop:
val =100
while val>=1:
    print(val)
    val-=1

#20: even numbers:
for i in range(1, 51):
    if i % 2 == 0:
        print(i)

#21: Multiplication table:
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

#22: sum of first n natural numbers:
n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    total_sum = sum(range(1, n + 1))
    print(f"The sum of the first {n} natural numbers is: {total_sum}")

#23: continue, break:
for i in range(1,21):
    if i%3==0:
        continue
    if i==15:
        break
    print(i)

#24: Emp id in list:
empids = [101, 102, 103, 104, 105]
tid = int(input("Enter the employee ID to search: "))

for emp_id in empids:
    if emp_id == tid:
        print(f"Employee ID {tid} found.")
        break
else:
    print(f"Employee ID {tid} not found.")

#25:GLOBAL AND LOCAL VARIABLE:
g_var = "Initial g"

def manage_variables():
  global g_var
  l_var = "Initial l"
  print("Inside function (before):")
  print("Global variable:", g_var)
  print("Local variable:", l_var)

  g_var = "Modified g"

manage_variables()
print("\nOutside function (after):")
print("Global variable:", g_var)