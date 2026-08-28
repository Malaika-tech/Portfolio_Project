#String Data Type (Primitive Data Type )
Firstname = "Malaika"
Lastname = "Khan"  
fullname = Firstname + " " + Lastname #cancatenation of two strings
print("Name of student is:", fullname)

def sum_two_numbers():
	number1 = float(input("Enter the first number: "))
	number2 = float(input("Enter the second number: "))
	return number1 + number2


number1 = 2      #integer Data Type (Primitive Data Type )
number2 = 3  #Float Data Type (Primitive Data Type )

result = number1 + number2 #Addition of two numbers
result1 = number1 - number2 #Subtraction of two numbers
print("The sum of two numbers is:", result)
print("The sum of your numbers is:", sum_two_numbers())

print("The difference of two numbers is:", result1)
print(Firstname, "Subtract two numbers", result)
print(f"First Name is {Firstname} and Last Name is {Lastname}") #f-string
print(f"Last Name in uppercase is {Lastname.upper()}") #Uppercase of string
print("Multiplication of two numbers is:", number1 * number2) #Multiplication of two numbers
print("Division of two numbers is:", number1 / number2) #Division of two numbers
print("floor division of two numbers is:", number1 // number2) #floor division of two numbers
print("Modulus of two numbers is:", number1 % number2) #Modulus of two numbers  
print("Exponent of two numbers is:", number1 ** number2) #Exponent of two numbers
length = len(Firstname) #length of string
print("Length of string is:", length)
fruits = ["apple", "banana", "cherry"] #List Data Type (Non-Primitive Data Type )
print("Fruits are:", fruits)

#Primitive Data Types in Python
"""string (str name = "KHAN")
integer (int age = 22)
Float (float height = 5.8)
Boolean (bool is_student = True)"""

x = 5
x = "Malaika" #Dynamic Variable Typing in Python

#cancatenation of two strings
# +
fullname = Firstname + " " + Lastname   
print("Name of student is:", fullname) #Malaika Khan




