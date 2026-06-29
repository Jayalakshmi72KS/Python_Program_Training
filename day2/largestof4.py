a=int(input("enter first value"))
b=int(input("enter second value"))
c=int(input("enter third value"))
d=int(input("enter fourth value"))
if(a>=b and a>=c and a>=d):
    print("A is the largest")
elif(b>=a and b>=c and b>=d):
     print("B is the largest")
elif(c>=a and c>=b and c>=d):
     print("C is the largest")
else:
    print("D is the largest")
    
    
