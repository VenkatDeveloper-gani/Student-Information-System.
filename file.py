class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course
    def display(self):
        print(f"Name   : {self.name}")
        print(f"Course : {self.course}")
        print("-" * 25)
# Create multiple student objects
student1 = Student("Rahul", "Python")
student2 = Student("Priya", "Data Analytics")
student3 = Student("Krishna", "Web Development")
# Display each
student1.display()
student2.display()
student3.display()

