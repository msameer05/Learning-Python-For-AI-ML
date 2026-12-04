# In this chapter we will learn about DUNDER METHODS in python.
# DUNDER METHODS:
#               "It is also called a magic method or special method."
#               "Dunder methods are special methods in python that start and end with double underscores (__)."
# for example: __init__, __str__, __add__, __len__, etc.

# * They automatically get called when we perform certain operations on objects of a class.

# * They help you
#  1. To customize the behavior of built-in operations for your class.
#  2. make your class object behave like built-in types.(like int, str, list, etc.)

# * when you use dunder methods, you use the return statement to return the value from the method.

class Animal:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Animal name is {self.name}"

obj = Animal("Lion")
obj2 = Animal("Tiger")
print(obj)  # This will call the __str__ method and print "Animal name is Lion"
print(obj2)  # This will call the __str__ method and print "Animal name is Tiger"

class Numbers:
    def __init__(self, num):
        self.num = num

    def __add__(self, other):
        return self.num + other.num

num1 = Numbers(5)
num2 = Numbers(10)
print(num1 + num2)  # This will call the __add__ method and print 15