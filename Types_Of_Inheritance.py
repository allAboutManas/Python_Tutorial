""" Single Inheritence """



class Employee:
    start_time="10am"
    end_time="6:30pm"

   


class Teacher(Employee):
     def __init__(self,subject):
        self.subject= subject


class AdminStaff(Employee):
     def __init__(self,role):
        self.role=role


class Accountant (AdminStaff):
    def __init__ (self, salary,role):
        super().__init__(role)
        self.salary=salary
        


t1 =Teacher("Physics") 

# t1.change_time("6pm")

a1 =Accountant("50000","CA")



staff1= AdminStaff("Bounty Hunter")
print(f"{t1.subject}, {t1.start_time}, {t1.end_time} ,{staff1.role},{a1.salary},{a1.role}")
