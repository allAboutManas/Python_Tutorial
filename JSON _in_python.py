import json

json_str='{"name":"Manas","Designation":"Observer","isPresent":true}'

py_obj= json.loads(json_str)

print(py_obj)


python_dict={
    "name":"manas",
     "isObserver":True
}

json_data= json.dumps(python_dict)
print(json_data)


""" if we are dealing with the data in same file 

then we use json.loads(),json.dumps() method 
but when we dealing with external files 
we need to use json.load() and json.dump()
method
 """