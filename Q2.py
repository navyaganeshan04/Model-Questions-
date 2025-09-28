x=int(input("Enter 1st number: "))
y=int(input("Enter 2nd number: "))
z=int(input("Enter 3rd number: "))
if (x>=y) and (x>=z):
    print(x," is largest number.")
elif (y>=x) and (y>=z):
    print(y," is largest number.")
else:
    print(z," is largest number.")
