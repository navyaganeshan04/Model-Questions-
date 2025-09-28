a=[13,4,6,7,8,5,2]
b=[7,5,1,9,6,2,11 ]
c=[]
for i in a:
    for j in b:
        if i==j:
            c.append(i)
print("Common members:",c)