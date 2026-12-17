from user import User


class UserValidator:
    def __init__(self):
        pass
    def validate(self, user:User) -> bool:
        if '@' not in user.email:
            print("'@' must be in eamil")
            return False
        
        if not user.name or user.name.startsWith(" "):
            print("Name cannot be empty or start with a space")
            return False
        return True