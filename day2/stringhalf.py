name=input("Enter the name")
mid=len(name)//2
#name(start end)
firstpart=name[:mid]
secondpart=name[mid:]
#reverse
revfirstpart=firstpart[::-1]
revsecondpart=secondpart[::-1]
result=revfirstpart+revsecondpart
print(result)