s=input("Enter a string:")
s=s.lower()
rev=s[::-1]
if s==rev:
    print(s,"is palindrome")
else:
     print(s,"is not palindrome")
