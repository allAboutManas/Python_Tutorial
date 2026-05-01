try:
     x = int(input("Enter the number"))
     ans=10/x

except ZeroDivisionError:
    print("can't divide a number by zero")

else:
    print(f"the ans is {ans}")  
    