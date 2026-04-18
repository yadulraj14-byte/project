

#Area of a circle

radius=float(input("Enter the radius:"))
area=3.14*(radius**2)
print("Area=",area)

#Area of a rectangle

length=float(input("Enter the length: "))
width=float(input("Enter the width: "))

area = length * width
print("Area=",area)

#calculate simple interest

principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest: "))
time = float(input("Enter the time in years: "))

simple_interest=(principal*rate*time)/100

print("simple interst is ",simple_interest)

#square of a number

num = float(input("Enter a number: "))
square= num*num
print("Square of the number is:",square)

#cube of a number

num = float(input("Enter a number : "))
cube = num **3
print("Cube of the number is=",cube)

#perimeter of a rectangle
length=float(input("Enter the length: "))
width=float(input("Enter the width: "))

perimeter = 2*(length*width)
print("Perimeter of the rectangle is:",perimeter)

#average of three numbers

num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))
num3=float(input("Enter third number: "))

average = (num1+num2+num3)/3

print("Average =",average)