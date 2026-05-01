""" By using this with keyword we do not need to explicity close the file . When all the operations performed it will be closed automatically """

with open("sample.txt", "r") as f:
     data = f.read()
     print(data)

      

# print(data)