""" Decorators are flexible way to modify or extend behavior of functions or methods, without changing their actual code.

    A decorator is essentially a function that takes another function as an argument and returns a new function with enhanced functionality.  """



class Laptop:
    storage_type="ssd"

    def __init__ (self, ram , storage):
        self.ram= ram
        self.storage=storage

    def print_info(self): # instance method
        print(f"laptop has {self.ram} and {self.storage} & storage type is {self.storage_type}") # access the classes and instance attributes

    @classmethod # this is decorator used to make a class method    
    def get_storage_type(cls):
        print(f"the storage type is {cls.storage_type}")

    @staticmethod
    def calc_discount(price,discount):
        finalprice= price-(discount*price/100)
        print(f"final price is now {finalprice}")


l1 =Laptop( "8gb","256gb")
l2= Laptop( 16,512)

l2.print_info()

Laptop.get_storage_type()

l1.calc_discount(100000,50)