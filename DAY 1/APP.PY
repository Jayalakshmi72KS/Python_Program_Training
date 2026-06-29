a=int(input("enter the amt"));
if(a>2000):
    c=a//2000
    count1=int(0)
    count1=+1
elif(a>500):
    c=a//500
    count2=int(0)
    count2=+1
elif(a>200):
    c=a//200
    count3=int(0)
    count3=+1
elif(a>100):
    c=a//100
    count4=int(0)
    count4=+1
elif(a>50):
    c=a//50
    count5=int(0)
    count5=+1
elif(a>20):
    c=a//20
    count6=int(0)
    count6=+1
elif(a>10):
    c=a//10
    count7=int(0)
    count7=+1   
elif(a>2):
    c=a//2
    count8=int(0)
    count8=+1
elif(a>1):
    c=a//1
    count9=int(0)
    count9=+1   
else:
    print("invalid amount")

print("2000 notes:",count1,"500 notes:",count2, "200 notes:",count3, "100 notes:",count4,"50 notes:",count5,"20 notes:",count6,"10 notes:",count7,"2 notes:",count8,"1 notes:",count9)