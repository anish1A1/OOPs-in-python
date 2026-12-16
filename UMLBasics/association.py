
# Association
# Rule: Two class interact, neither owns the other
# Example: A driver drives a Car, if driver leaves the car still exists
# Diagram: Driver ---> Car 

class Teacher:
    def __init__(self, name:str) -> None:
        self.__name = name 
    
    def get_name(self) -> str:
        return self.__name
    
    def teach(self, s: "Student") -> None:
        print(f"{self.__name} is teaching {s.get_name()}")
        return
    

class Student: 
    def __init__(self, name:str) -> None:
        self.__name:str = name
    
    def get_name(self) -> str:
        return self.__name

teacher1 = Teacher("Ankush")
student1 = Student("James")


teacher1.teach(student1)