A=int(input("Enter first value"))
B=int(input("Enter second value"))
C=int(input("Enter third value"))
if(A>=B and A>=C):
    if(B>=C):
        print("Second largest value is:",B)
    else:
        print("Second largest value is:",C)
elif(B>=A and B>=C):
    if(A>=C):
        print("Second largest value is:",A)
    else:
        print("Second largest value is:",C)
elif(C>=B and C>=A):
    if(B>=A):
        print("Second largest value is:",B)
    else:
        print("Second largest value is:",A)
