# Aggregation
# Rule: A container holds references to object, but those objects can exists independently
# Example: A Department has Professors. If the Department closes, the Professors still exist.
# Diagram: Department ◇── Professor (Diamond touches the Container).


from typing import List
# Student Class (can exist independently)

class Student:
    def __init__(self, name:str, roll_no:int) -> None:
        self.__name:str = name
        self.__roll_no = roll_no
    
    @property
    def name(self) -> None:
        return self.__name
    
    @property
    def roll_no(self) -> None:
        return self.__roll_no
    
    
# Department Class (contains Students - Aggregation)
class Department:
    def __init__(self, dept_name:str) -> None:
        self.__dept_name = dept_name 
        self.__students: List[Student] = []
        # this will conatin student
    
    def add_student(self, student: Student) -> None:
        self.__students.append(student)
    
    def show_student(self) -> None:
        print(f"\nStudents from {self.__dept_name} Department:")
        for student in self.__students:
            print(f"  - {student.name}  (Roll No. : {student.roll_no})")
        
        
# creating Student Object (they exists independently)
student1:Student = Student("Anish", 101)
student2:Student = Student("Akash", 102)
student3:Student = Student("Amit", 103)
student4:Student = Student("Alup", 104)


# creating Department Object
cs_dept = Department("Computer Science")


cs_dept.add_student(student1)
cs_dept.add_student(student2)
cs_dept.add_student(student3)
cs_dept.add_student(student4)



cs_dept.show_student()

# We deleted the cs department
del cs_dept

# our Student still exists even if Department gets destrtoyed
# Our relationship is Department  <>--- Student
# Department stores student so diamond box is shown to Department (Has - A relationship)

print("Student still exists, e.g: ", student1.name)