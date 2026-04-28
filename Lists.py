""" mutable sequence of values """

marks=[22,55,13,16,18,20,]

# print(marks[5])
# print(len(marks))

""" List Methods """
# marks.append(9)
# marks.insert(0,5)
# marks.sort()
# print(marks)

idx=0

for i in marks:
    if (i==18):
        print(idx)
        break;
    idx+=1

print(idx)        