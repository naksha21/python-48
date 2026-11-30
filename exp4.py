psum=0
nsum=0
while True:
    num=int(input("enter the number:"))
    if num==-1:
        break
    if num>0:
        psum+=num
    elif num<0:
        nsum+=num
    print("the toal number of positive number is:",psum)
    print("the toal number of negative number is:",nsum)