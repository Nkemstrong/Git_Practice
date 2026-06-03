# print('hello world') # this is a comment, hello world will be printed to the console

# # MyProfile

# first_name = 'Nkem'
# print(first_name) # this will print the value of first_name to the console
# last_name = 'Gospel'
# print(last_name) 
# age = 25
# print(age) 
# gender = 'male'
# print(gender) 
# state = 'Abia'
# print(state) 
# LGA = 'Isuikwuato'
# print(LGA) 
# country = 'Nigeria'
# print(country) 
# religion = 'christianity'
# print(religion)
# course_of_study = 'enterprise python'
# print(course_of_study)

# Data Types, set, list, dictionary

fruits = ['apple,' 'banana', 'cherry'] #This is a list
fruits = ('apple,' 'banana,' 'cherry') # This is a Tuple
dict_1 = {'fruit': 'apple','Animals': 'Goat', 'Cars': 'Toyota'} # This is a dictionary it has key values
set_1 = {2, 3, 3, 5,5, 6, 7, 8 }
# print(set_1)

# name = 'nkem gospel'
# name_1 = '    Johnson Okon   '
# strip = name_1.strip()
# print(name.capitalize())
# print(name.upper())
# print(len(name))
# print(len (name_1))
# print(strip)
# print(len(strip))
# print(name_1.split())
# print(name_1.title())

# # lIST
fruits = ['apple', 'banana', 'cherry', 'Mango','pawpaw']

# # Access (index [starts:end:step])
print(fruits[2:1])
print(fruits[1])
print(fruits[3])
print(fruits[-1])

# print(fruits[0])
# print(fruits[2])
# print(fruits[-1])
print(fruits[1:4])
print(fruits[1:4:2])
print(fruits[1:3:1])
print(fruits[0::4])
# print(fruits[0:])
print(fruits[0::4])
print(fruits[1::3])
# print(fruits[-1::-4])
# print(fruits[-1::-3])


# # # slicing []s
# print(fruits[0:11])
# print(fruits[1:3])
# print(fruits[0:-1])

num = [1, 2, 3, 4, 5, 6]
print(num[4:])
print(num[5:1:-1])
print(num[3:5:1])
print(num[2:4])
print(num[-1::-1])
print(num[-1:-6:-2])
print(num[-2:-4:-1])
print(num[-3:-6:-2])
print(num[-2::-4])
print(num[4:1:-2])
print(num[-1::-4])

dict_1 = {'fruit': 'apple','Animals': 'Goat', 'Cars': 'Toyota'}
print(dict_1['fruit'])
print(dict_1['Animals'])
print(dict_1['Cars']) 
 
num = [0,1,2,3,4,5,6,7,8,9]  
print(num[0:6])
print(num[0:10:2])
print(num[-5::-1])










# # APPEND
# fruits.append('orange')
# print(fruits)

# INSERT(index, value)
# fruits.insert(1, 'grape')
# print(fruits)

# # REMOVE(value to remove)
# fruits.remove('banana')
# print(fruits)

# #POP(use index to remove)
# fruits.pop(1)
# print(fruits)

# # SORT(arranges an elements in a specific order)
# fruits.sort()
# print(fruits)

# REVERSE(changes the order of elements so that the first element becomes the last and the last element becomes the first)
# fruits.reverse()
# print(fruits)

# # len(function is used to get the length of a list, string, or any other iterable object).
# print(len(fruits))

# Dict = {key:value'key:value}
# dict_1 = {'fruit': 'apple','Animals': 'Goat', 'Cars': 'Toyota'} # This is a dictionary it has key values
# set = {item1, item2, item3}
# set_1 = {2, 3, 3, 5,5, 6, 7, 8 }

# Dictionary
# My_Profile = {'name': 'Nkem Gospel','age': 18, 'course': 'Enterprise python'} # This is a dictionary it has key values
# print(My_Profile['name'])
# print(My_Profile['age'])
# print(My_Profile['course'])

# # Set
# car = {'Toyota', 'Honda', 'BMW', 'Mercedes', 'Audi'} # This is a set it has unique values
# print(car)

# # Tuple
# fruits = ('apple,' 'banana,' 'cherry') # This is a Tuple it is immutable (cannot be changed)
# print(fruits[0])

# indentation is very important  in python, it is used to define the scope of loops, functions, and classes.
# name = 'nkem gospel'
# name = name.title()

# age = 25

# if age > 25:
#     print('You are an adult')
# else:
#     print('You are not an adult')
    
#  # f-string is a string literal that is prefixed with 'f' or 'F'. It is used to format strings by embedding expressions inside curly braces {}. it can also beused to add a description on the terminal.   
# print(f'My name is {name}')

# # Modify
# list = [1,2,3,4,5]
# list.append(80)
# print(list)

# # Insert
# list.insert(3, 25)
# print(list)

# # Remove
# list.remove(4)
# print(list)

# # pop removes an element from a list and returns it. If no index is specified, it removes and returns the last item in the list.
# list.pop()
# print(list)

# # sorting; a list in ascending order
# list.sort()
# print(list)

# # reverse
# list.reverse()
# print(F' reversed list is: {list}')

# # Dictionary contd.

# Student = {'name': 'Nkem Gospel','age': 18, 'score': 82,'course': 'Enterprise python'} # This is a dictionary it has key values
# print(f"Student's name is: {Student['name']}")
# print(f"Student's age is: {Student['age']}")
# print(f"Student's score is: {Student['score']}")
# print(f"Student's course is: {Student.get('course')}") # this is another way to access the value of a key in a dictionary using the get() method. it returns None if the key is not found in the dictionary.

# # Add
# Student['grade'] = 'A'
# print(f'This is my profile: {Student}')
# Student['model'] = 'benz'
# print(f'This is my profile and my car model: {Student}')

# # Delete
# del Student['age']
# print(f'This is my profile after deleting age: {Student}')

# CLASS WORK: Build a book dictionary that contains the title, author, year of publication, and price. Update the price. Add 'in_stock': True. Then, print out the information in a readable format.
book = {
    'title': 'The Great Gatsby',
    'author': 'F. Scott Fitzgerald',
    'year': 1925,
    'price': 10.99
}
book['price'] = 12.99
book['in_stock'] = True
if book['in_stock']:
    print('Book is in stock')
else:
    print('Book is not in stock')
print(f"Book Title: {book['title']}")
print(f"Author: {book['author']}")
print(f"Year of Publication: {book['year']}")
print(f"Price: ${book['price']}")
print(f"In Stock: {book['in_stock']}")