class Student:
     college_Name = "D.N. College" # class
     def __init__ (self):  # This is default constructor
        print("obj is being constructed...")

     def __init__(self,name,cgpa): # This is paramterized Constructor
        self.name = name #instance
        self.cgpa=cgpa 
     def get_cgpa(self):
        return self.cgpa

stu1 = Student("John",9.8)
stu2 = Student("Harry",8.9)


# print(stu1.name)

print(Student.college_Name)

print(f"{stu1.name} has cgpa of {stu1.get_cgpa()}")