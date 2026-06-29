num=input()

increasing=True
decreasing=True

for i in range(len(num)-1):
    #increasing
    if int(num[i+1])!=int(num[i])+1:
        increasing=False
    #decreasing
    elif int(num[i+1])!=int(num[i])-1:
        decreasing=False    
if increasing:
    print("increasing fancy number")
elif decreasing:
    print("decreasing fancy number")
else:
    print("no fancy number")