# class is a blueprint or templete
# init method - constructor value initaltize
# self parameter =  reference or connection build btw class and object - fix
# class Student: # student class
#     def __init__(self, name, grade, percentage): # method
#         self.name = name # attribute
#         self.grade = grade # attribute
#         self.percentage = percentage

#     def student_details(self): # This is a method
#         print(f"{self.name} is in class {self.grade}, with {self.percentage}%")

# Object is an insteance of a class
# student1 = Student("Anish", 10, 88)
# # print(student1.name, student1.grade)

# student2 = Student("Madhav", 11, 65)
# # print(student2.name, student2.grade)

# # student1.student_details()
# # student2.student_details()

# # print(student1.__dict__)

# # modify object attribute
# print(student1.percentage)
# student1.percentage = 89 # modify
# print(student1.percentage)

# delete student1.percentage
# del student1.percentage
# print(student1.__dict__)

# # delete object
# del student1

# 4 features in OOPs
# Abstraction
# Encapsulation
# Inheritance
# Polymorphism

# Abstraction - hidding unnecessary details from users through class, methods

# class Student: # student class
#     def __init__(self, name, grade, percentage): # method
#         self.name = name # attribute
#         self.grade = grade # attribute
#         self.percentage = percentage

#     def student_details(self): # This is a method - abstraction
#         print(f"{self.name} is in class {self.grade}, with {self.percentage+2}%") # hidden from user

# # Object is an insteance of a class
# student1 = Student("Anish", 10, 88)
# student2 = Student("Madhav", 11, 65)

# Encapsulation - Restrict access to certain attributes or methods to protect data and enforce controlled access

# class Student: # student class
#     def __init__(self, name, grade, percentage): # method
#         self.name = name # attribute
#         self.grade = grade # attribute
#         self.__percentage = percentage # double underscore limits access

#     def get_percentage(self):
#         return self.__percentage

#     def student_details(self): # This is a method
#         print(f"{self.name} is in class {self.grade}, with {self.percentage}%")

# # Object is an insteance of a class
# student1 = Student("Anish", 10, 88)
# student2 = Student("Madhav", 11, 65)

# print(student1.__percentage) # error
# print(student1.percentage) # error
# print(student1.get_percentage)

# Inheritance - Allows one class (child) to reuse the property and ethods of another class (parent).

# This is parent class
class Student: # student class
    def __init__(self, name, grade, percentage): # method
        self.name = name # attribute
        self.grade = grade # attribute
        self.percentage = percentage

    def student_details(self): # This is a method
        print(f"{self.name} is in class {self.grade}, with {self.percentage}%")

# Object is an insteance of a class
student1 = Student("Anish", 10, 88)
student2 = Student("Madhav", 11, 65)

# This is child class
class GraduateStudent(Student): # GraduateStudent child class inherit properties and ethods from student parent class
    def __init__(self, name, grade, percentage, stream): # old parameters from parent class and new parameters in child class
        super().__init__(name, grade, percentage) # call parent class init
        self.stream = stream # this is new attribute in child class

    def student_details(self):
        super().student_details() # method inherit from parent class
        print(f"Stream is {self.stream}")
    

# Object
Grad_Student1 = GraduateStudent("Keshav", 12, 98, "PCM")
# print(Grad_Student1.stream)
# print(student1.percentage)

Grad_Student1.student_details()

# Polymorphism - 

class Student: # student class
    def __init__(self, name, grade, percentage): # method
        self.name = name # attribute
        self.grade = grade # attribute
        self.percentage = percentage

    def student_details(self): # This is a method
        print(f"{self.name} is in class {self.grade}, with {self.percentage}%")

# Object is an insteance of a class
student1 = Student("Anish", 10, 88)
student2 = Student("Madhav", 11, 65)

# This is child class
class GraduateStudent(Student): # GraduateStudent child class inherit properties and ethods from student parent class
    def __init__(self, name, grade, percentage, stream): # old parameters from parent class and new parameters in child class
        super().__init__(name, grade, percentage) # call parent class init
        self.stream = stream # this is new attribute in child class

    def student_details(self):
        super().student_details() # method inherit from parent class
        print(f"Stream is {self.stream}") 
    

# Object
Grad_Student1 = GraduateStudent("Keshav", 12, 98, "PCM")
# print(Grad_Student1.stream)
# print(student1.percentage)

Grad_Student1.student_details()