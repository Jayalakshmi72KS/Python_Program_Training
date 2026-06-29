T=float(input("enter tickets:"))
a=int(input("1:student 0:not student :"))
t=200*T
print("original ticket price: ",t)
if(a==1):
    print("STUDENT")
    ticket=t*5/100
    print("Student Discount available",ticket)
else:
    print("ADULT")
    ticket=t

if(T>=15):
    print("Discount for tickets more than 15 available")
    ticket=t*20/100
A=t-ticket
print("discount rate:",ticket)
print("final amount",A)



n=int(input("enter the array size: "))
for i in range(n):
    nums=int(input("enter the values"))
print("Input: ",nums)