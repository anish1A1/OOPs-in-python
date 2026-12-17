
# A User class doing what it only needs to do

class User:
    def __init__(self, name, age, email):
        self.__name = name
        self.__age = age
        self.__email = email
    
    @property
    def name(self):
        return self.__name    
    
    @property
    def email(self):
        return self.__email
    
    def is_adult(self) -> bool:
        return self.__age >= 18 
    
    def get_user_info(self) -> str:
        return f"This is {self.name} and my age is {self.__age}"