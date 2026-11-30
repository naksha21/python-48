n=int(input('enter thr the number:'))
temp=n
rev=0
while(n>0):
    d=n%10
    rev=rev*10+d
    n//=10
if temp==rev:
    print("it is a palindrome")
else:
    print("it is not a palindrome")