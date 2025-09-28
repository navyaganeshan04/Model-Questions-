print("Enter 2 numbers: ")
x=int(input())
y=int(input())
a=x
b=y
while b!=0:
    temp=b
    b=a%b
    a=temp
gcd=a
lcm=int((x*y)/gcd)
print("LCM of {0},{1}={2}".format(x,y,lcm))
print("GCD of {0},{1}={2}".format(x,y,gcd))