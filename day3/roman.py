inputRoman=input("enter the roman value")
romandict={
    'I':1,
    'V':5,
    'X':10,
    'L':50,
    'C':100,
    'D':500,
    'M':1000
    }

total=0
for i in range(len(inputRoman)-1):
    if romandict[inputRoman[i]]<romandict[inputRoman[i+1]]:
        total=total-romandict[inputRoman[i]]
    else:
        total=total-romandict[inputRoman[i]]

total=total+romandict[inputRoman[-1]]
print(total)
