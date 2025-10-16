print("jadida is so beautiful")

# what are variables in python
# variables are used to store data in python

# conventions in naming variables
# 1. variable names can contain letters, numbers, and underscores
# 2.  variable names cannot start with a number
# 3.  variable names cannot contain spaces
# 4.  variable names are case-sensitive
# 5.  variable names cannot be a reserved word in python


PASCALCASE = "This is PascalCase"
camelCase = "This is camelCase"
snake_case = "This is snake_case"

print(PASCALCASE)
print(PASCALCASE)

# case functions in python
print(PASCALCASE.lower())
print(camelCase.upper())
print(snake_case.title())
print(snake_case.capitalize())

# meaning of data types in python
#  data types are the labels that tell your program how to handle different pieces of information

# Data Types in Python
# 1. String
# 2. Integer
# 3. Float
# 4. Boolean
# 5. List
# 6. Tuple
# 7. dictionary
# 8. set

# examples of data types in python
string_var = "This is a sting variable"
int_var = 10
float_var = 10.5
bool_var = True
list_var = [1, 2, 3, 4, 5,]
fruits = ["apple", "banana", "cherry"]
tuple_var = (1, 2, 3, 4, 5)
dict_var = {"name": "John", "age": 30, "city":"New York"}
set_var = {1, 2, 3, 4, 5}

name = "jadida"
age = 66
sentence = "my name is " + name + " and i am learning python" 
sentence = "my name is " + name + " and i am " + str(age) + " years old"
print(sentence)

# difference between list and tuple
# list is mutable (can be changed) and tuple is immutable (cannot be changed)

# difference between set and tuple

# casting in python
str()
int()
float()
tuple()
set()
list()
dict()
bool()

# strings in python
first_name = "jadida"
last_name = "sulyman"
full_name = first_name + " " + last_name
print(full_name)

# meaning of concatenation
# to join two or more strings together

# indexing in python
sentence = "hello, welcome to python programming"
print(sentence[0])
print(sentence[1])
print(sentence[2])
print(sentence[3])
print(sentence[4])

# slicing in python
print(sentence[0:6])
print(sentence[6:14])
# skiping in python
sentence = "the quick brown fox jumps over the lazy dog"
print(sentence[0:10:2]) # skiping every 2nd character
print(sentence[0:10:3]) # skiping every 3rd character

# escape characters in python
print("welcome jadidss\'s to python programming")
print("hello \n world")
print("name \t email \t phone \t address")
print("this is a backlash \\")


# Optional Argument in python 

# Numbers Math Operators
# + - / * % // **
print(10 + 5) # addition
print(10 - 5) # subtraction
print(10 * 5) # multiplication
print(10 / 5) # division
print(10 % 3) # modulus
print(10 // 3) # floor division
print(10 ** 3) # exponentiation
print(4 // 2)


# Random Numbers in Python
# user_input = int(input('Enter a value'))

import random
print('your random value is:', random.randint(0, 100))


# lets create a simple guessing game 
# import random
# Brain = ['Orange', 'Mango', 'Pawpaw', 'Cashew', 'lime']
# choice = random.choice(Brain)
# userInput = input('What is your guess')

# using if statements in python 
# if(userInput == choice):
#     print("Congratulations you got it 😳")
# else:
#     print("Try again next time 😭")


# Math Lib/func!ons 
import math 
print('SquareRoot', math.sqrt(64))
print('power',math.pow(3, 3))
print('logarithm',math.log(10))

# List 
items = ['Macbook 2017', 15000000, 'Iphone 17', 200000, True]

# indexing in a List 
# indexing means using numbers acess items found in a list 
# for example  
print(items[0])

# Changing items in a list 
changeItem = items[0] = 'Hp Pavillion'
print(items)


# change the last item into someting else 
changeItem = items[4] = 'I got it'
print(items)

# Adding items to the list
AddItem = items.append('end of item')
print(items)

AddItem = items.index('Hp Pavillion')
# returns the positional value 
print(AddItem)

# Popping items in the list removes the last item
items.pop(1)
print(items)

# Deleting items in the list
# del items 
# print(items)


# List comprehension 

for index, items in enumerate(items):
    print(index, items) 

# what is enumerate 
# enumerate is a function that adds a counter index to a list when looping n

# new_list = [ expression for item in iterable if condition] 
# expression -- what to put in the new list 
# item -- each element in the loop 
# iterable -- a list, range or any iterable 
# if condition - optional  

new_list = [x for x in range(5)]
print(new_list)


# User Input
# user input allows us to collect data from a user 

# Accep!ng numerical user Input 
# user_Input = int(input('Enter a value'))
# default value an input accepts is a string

# Accepting float user Input
# user_Input = float(input('Enter a value'))
# wizard math 
# print(user_Input + 5)

# Checking for even and odd numbers

num = int(input('Enter a number'))

# check if the number is even or odd 
if num % 2 == 0:
    print('Even number')
else:
    print("odd number")
