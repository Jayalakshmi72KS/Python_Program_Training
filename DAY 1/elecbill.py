n=float(input("bill amount"))
c=0
if(n>100):
    c=c+(n*1.50)
    if(n>0):
        n=n-100
elif(n>100):
    c=c+(n*2.50)
    if(n>0):
        n=n-200
elif(n>200):
    c=c+(n*4)
print("amount is:",c)

    