
# Inheritance
# Always Remember if the parent class uses init dunder method then, when used dunder method in child class too
# Always add the parameter same as parent class and also call super().__init__(name, age) as below.
class Animal:
    def __init__(self, name:str, age:int):
        self.name = name
        self.age = age
        
    def eat(self):
        return "I am eating"
    def sleep(self):
        return "I am sleeping"

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed
        
    def bark(self):
        return "I am barking."
    
    def display(self):
        return f"Name: {self.name}"
    
    

obj = Dog("Aryan", 18, "bihari")
print(obj.display())
print(obj.bark())
print(obj.bark())
print(obj.breed)
