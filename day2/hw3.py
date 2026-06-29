r = 5
c = 8

for i in range(r):
    if i == 0 or i == r-1:
        print("*"*c)
    else:
        print("*" + " "*(c-2) + "*")
        