s={1,2,4,5,2,7}

s1={7,6,8,10,11,12}

print(s)
# s.clear(). #empties the set
s.remove(5) # remove a val
s.pop()
s.add(9)
print(s.union(s1)) # returns new union
print(s.intersection(s1)) # returns new intersetion
print(s)
