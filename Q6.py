def factorial():
    f=1
    n=int(input("Enter a number:"))
    num=n
    while True:
        if n==0:
            break
        else:
            f*=n
            n-=1
    print("factorial of",num,"is",f)
factorial()