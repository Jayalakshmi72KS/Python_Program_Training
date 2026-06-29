t=int(input("Number of Tyres"))
v=int(input("Number of Vehicles"))
c=(t-v*2)//2;
b=v-c;
if(t==0 or v==0):
    print("error");
elif ( c<=0 or b<=0):
    print("error");
else:
    print("number of car : ",c)
    print("number of Bike : ",b);

