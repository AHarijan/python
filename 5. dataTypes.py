"""
1. Numeric Types

int → integer numbers (10, -5, 0)

float → decimal numbers (3.14, -0.5)

complex → complex numbers (2 + 3j)

2. Boolean Type

bool → True or False

3. Text Type

str → string (text)

4. Sequence Types

list → ordered, changeable list

tuple → ordered, unchangeable list

5. Set Types

set → unordered unique values

6. Mapping Type

dict → key–value pairs

"""

# INT (INTEGER) DATATYPE IN PYTHON

# int means whole number without desimal

a = 10
b = -20
c = 0

print(a, b, c)

# to check the datatypes

print(type(a))
print(type(b))
print(type(c))

# FLOT DATATYPE IN PYTHON 

# Float means number with decimals

x = 3.14
y = -2.5
z = 0.0

print(x, y, z)

# tocheck data types 

print(type(x))
print(type(y))
print(type(z))

#Type conversion (casting) with float

#int --> float

num_int = 5
num_float = float(num_int)
print(num_int)




# BUILT-IN FUNCTIONS AND USEFULL THINGS IN FLOAT

# type() - to check datatype
val = 4.75
print(type(val))

# float() - to convert other typs to float

print(float(7))
print(float(2.7))

# round() - to round float values

pi = 3.14159265

print(round(pi))
print(round(pi, 2)) #int with 2 decimals
print(round(pi, 3)) #int with 3 decimals

# Basic Arathematic operators

a = 10
b = 3

#addition

print(a + b)

# Subtraction

print(a - b)

#Multiplication

print(a * b)

# Division

print(a / b)  #gives the number as floot

print(a // b)  # removes the digits after decimal and shows only the while number

# remander

print(a % b)

#Power (EXPONENT)

print(a ** b)


########Comparision Operators#############

x = 10
y = 20

print( x == y) #false
print( x != y) #true
print( x > y) #false
print( x < y) #true
print( x >= 10) #true
print( x <= 20) #true


# TYPE CONVERSION (CASTING) WITH INT

f1 = 3.9
f2 = 5.1

print(int(f1)) #3
print(int(f2)) #5

# STRING --->  INT (STRING MUST BE A WHOLE NUMBER)

s1 = "10"
s2 = "20"

print(int(s1)) #10
print(int(s2)) #20

# INVALID CONVERATION (WILL GIVE ERROR IF YOU TRY)

int("10.5")  #value error (string has decimals)
int("abd")   #value error 

