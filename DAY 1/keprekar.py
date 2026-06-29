n=int(input("enter number"))
sum=n*n
digits=len(str(n))
right=sum%(10**digits)
left=sum//(10**digits)

if left+right==n:
    print("keprekar number")
else:
    print("not keprekar number")
    
