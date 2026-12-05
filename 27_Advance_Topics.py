# In this topic we will learn more advanced topics in python programming.
# 1. Decorators:-
#               A decorator wraps a function to add extra behaviour without modifiying its code. think of its as gift wrapping the gift (function) is still the same but its now has wrapper around it.

def timer(func):
    def wrapper():
        print("starting....")
        func()
        print("Done....")
    return wrapper

@timer
def greet():
    print("hello!")

greet()

# ANOTHER EXAMPLE OF DECORATOR:-

def extragreeting(func):
    def wrapper():
        print("hello  nice to meet you  sir.")
        func()
        print("thankyou. visit again..")
    return wrapper

@extragreeting
def greetings():
    print("Good Morning!")

greetings()

# 2.Args and kwargs:-
#                   When you don't know how many arguments or functions will recive , use *args (for positional arguments) and **kwargs (for keyword arguments) to handle them.

def total (*args):
    return sum (args)
print(total(1,2,3,4))
print(total(10,20))

def profile(**kwargs):
    for k, v in kwargs.items():
        print(f"{k} : {v}")
profile(name="Alice", age=30, city="New York")

# ANOTHER EXAMPLE OF ARGS AND KWARGS:-

def addition(*args):
    s = 0
    for i in args:
        s = s + i
    return s
print(addition(1, 2, 3, 4, 5))

def info(**kwargs):
    return kwargs
print(info(name="Alice", age=30, city="New York"))


# 3.Comprehensions:-
#                   Comprehensions are a concise way to create lists, sets, or dictionaries in Python

# List comprehension
SQUARES = [x**2 for x in range(5)]
evens = [x for x in range(10) if x%2 == 0]

# Set comprehension
unique = { x%3 for x in range (10)}

# Dictionary comprehension
squared = {x: x**2 for x in range(5)}


# 4.Lambda Functions:-
#                   Lambda functions are small anonymous functions defined using the lambda keyword. They can take any number of arguments but can only have one expression.

square = lambda x:x**2
add = lambda a,b : a+b
check = lambda x : "even" if x%2 == 0 else "odd"

print(square(5))
print(add(3, 4))
print(check(6))

# 5.Map() , Filter() and Zip():-
#                   Map() applies a function to all items in an iterable, filter() filters items based on a condition, and zip() combines multiple iterables into tuples.
num = [1,2,3,4,5]
# map - transform every item in the iterable
double = list(map(lambda x : x*2, num))
# filter - filter items based on a condition
even = list(filter(lambda x : x%2 == 0, num))
# zip - combine multiple iterables into tuples
names = ["a" , "b" , "c"]
ages = [20, 30, 40]
zipped = list(zip(names, ages))


# 6. Module and Packages:-
#                   A module is a single file containing Python code, while a package is a collection of modules organized in a directory hierarchy. You can import modules and packages to use their functionality in your code.

import math
import random
from datetime import datetime

print(math.sqrt(16))
print(random.randint(1, 100))
print(datetime.now())
