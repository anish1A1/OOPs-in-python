# All the Database code is written here.
from user import User

class UserRepository:
    def __init__(self, db, user, password):
        self.__db = db
        self.__user_db = user
        self.__password_db = password
        
    def save_to_db(self, user_obj:User) -> None:
        print(f"Saving to {self.__db}, the user {user_obj.name} is being saved")
    
    def delete_from_db(self, user_obj:"User"):
        print(f'Deleting {user_obj.name} user from {self.__db}')
    
    