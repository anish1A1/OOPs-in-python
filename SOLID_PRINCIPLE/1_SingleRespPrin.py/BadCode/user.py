
# This is a Bad Example you are doing every process in a single class
# ❌ Bad Code (Violates SRP)


class User:
    def __init_(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

        if "@" not in email:
            print("'@' must be in email")
            return
        
    def get_user_info(self):
        print(f"This is {self.name} and my age is {self.age}")

    def is_adult(self) -> bool:
        return self.age > 18

    def save_to_database(self):
        print(f"{self.name} is getting saved to Database")

    def save_to_database(self):
        print(f"{self.name} is getting saved to Database")
