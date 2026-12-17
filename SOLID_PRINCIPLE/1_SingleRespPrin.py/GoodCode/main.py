# We will run all the code in this file

from user import User
from userrepository import UserRepository
from userValidator import UserValidator


# creating the obj for user


def register_form(name, age, email):
    user = User(name, age, email)
    validators = UserValidator()
    userRepository = UserRepository("UserDB", 'root', 'root')
    
    if validators.validate(user=user):
        userRepository.save_to_db(user_obj=user)
        print(f"Success {user.name} has been saved")
        return user
    else:
        print("Registration failed due to validation errors.")


if __name__ == "__main__":
    user1 = register_form('Anish', 22, 'a@.com')
    if user1:
        print(user1.get_user_info())
        print(user1.is_adult())
        
    print("-" * 30)
    user2 = register_form('Ayush', 17, 'a.com')
    if user2:
        user2.is_adult()
    
    
