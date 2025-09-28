x=[2,4,6,8,3,4,2,9]
y=[]
for i in x:
    if i not in y:
        y.append(i)
print(f'List without duplicate :{y} ')