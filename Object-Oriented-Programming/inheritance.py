
# Inheritance in Python

class Animal:
    def eat(self):
        print("Animals can eat")

class Dog(Animal):
    def bark(self):
        print("Dog can bark")

dog = Dog()

dog.eat()
dog.bark()
