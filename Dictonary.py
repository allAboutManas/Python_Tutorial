info={
    "name":"Tony Stark",
     "company":"Stark Industries",
     "age":30
}


# print(info)


""" Dictonary Methods """

print(info.keys())
print(info.values())
print(info.items())

print(info.get("name"))

info.update({
    "city":"New-York"
})

print(info)