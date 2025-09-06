# PIAIC Assingment
# Variable
name = "Abu bakar"
age = 18
is_student = True

print(type(name))
print(type(age))
print(type(is_student))
print("My name is", name, ", my age is", age, ", student:", is_student)

print("\n-----------------")

#Arithematic Operator
x = 20
y = 6
print("Addition, 20 + 6 =", x + y)
print("subtraction, 20 - 6 =", x - y)
print("Multiplication, 20 * 6 =", x * y)
print("Division, 20 / 6 =", x / y)
print("Floor division, 20 // 6 =", x // y)
print("Modulus, 20 % 6 =",x % y)
print("Exponent, 20 ** 6 = ", x ** y)

print("\n-----------------")

# Assignment operator
num = 10
num +=5
print("num:", num) 
num *=2
print("num:", num)
num -=4
print("num:", num)

print("\n-----------------")

# Comparison Operators
# Comparison operators are used to compare two values (a and b).
a = 15 
b = 12

print ("a == b :",a == b)  # Equal to
print ("a !=b :",a != b)   # Not equal to
print ("a < b :",a < b)    # Less than
print ("a > b :",a > b)    # Greater than
print ("a <= b :",a <= b)  # Less than or equal to
print ("a >= b :",a >= b)  # Greater than or equal to

print("\n-----------------")

# Logical Operators
# For the and operator, the output is True only if both values are True. If even one value is False, the output will be False.
# For the or operator, if at least one value is True, the output will be True. If both values are False, the output will be False.
# For the not operator, if the value is True, the output becomes False. If the value is False, the output becomes True.
p = True 
q = False 

print ("AND Operator :",p and q)

print ("OR Operator :",p or q )

print ("NOT Operator :",not(p))
print ("Not Operator :",not(q))

print("\n-----------------")

# Real-Life Example
price = 80 
total_price = price * 7

if 600 >= total_price:
    print("money is enough")
else:
    print("money is not enough")

print("Notebook Total price:",total_price)

print("\n-----------------")

# Bonus (Optional) 
# Take two numbers as input from the user
# Printed the sum of both numbers
# Checked whether the first number is greater than the second number or not
num1 = int(input("Enter first number :"))
num2 = int(input("Enter second number :"))

if num1 > num2:
    print("Yes, first number is greater")
else:
    print("No, first number is not greater")

print("Total sum of two numbers:",num1 + num2)