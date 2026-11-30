# POLYMORPHISM
"""
Poly means many, morph means forms. Polymorphism allows the same method
name to behave differently depending on which object calls it. This makes
your code highly flexible and extensible.

. Same method name works differently for different classes
. You don't need to remember multiple method names for similar actions
. Method Overriding: Child class provides its own version of a parent's method

Real life example: A "draw()" method on a Circle draws a circle,
on a Rectangle it draws a rectangle - same name,
different behavior
"""


class Animal:
    def __init__(self, name:str, age:int):
        self.name = name
        self.age = age
        
    def eat(self):
        return "I am eating"    
    
    def bark(self):
        return "I am Barking"
    
    def sleep(self):
        return "I am sleeping"

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed
    
    # OverRiding the method
    def bark(self):
        return f"{self.name} is barking."
    
    def display(self):
        return f"Name: {self.name}"
    
    

obj = Dog("Aryan", 18, "bihari")
print(obj.display())
print(obj.bark())
print(obj.bark())
print(obj.breed)

