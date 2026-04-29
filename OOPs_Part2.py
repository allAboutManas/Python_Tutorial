class Laptop:
    storage_type="ssd"

    def __init__ (self, ram , storage):
        self.ram= ram
        self.storage=storage

    def print_info(self): # instance method
        print(f"laptop has {self.ram} and {self.storage} & storage type is {self.storage_type}") # access the classes and instance attributes

l1 =Laptop( "8gb","256gb")
l2= Laptop( 16,512)

l2.print_info()