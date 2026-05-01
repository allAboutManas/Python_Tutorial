class BankAccount:
# if we have to make a field protected just a single underscore(_) but if we need to make the data field private then add double underscore(__) .

# There is no concept of data hiding in python . The concept is Data Mangling

    def __init__(self, name,balance):
        self.name=name,
        self.__balance=balance 

    def getBalance(self):
        return self.__balance

    def setBalance(self,newBalance):
        self.__balance=newBalance



acc1 =BankAccount("John Wick",10000)

print(acc1.getBalance())

