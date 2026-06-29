A=int(input("Enter water level in mm"))
if(A>0):
    if(A>=10):
        print("Heavy rain")
    elif(A>=5):
        print("Moderate rain")
    elif(A>=1):
        print("Light rain")
    else:
        print("No rain")
    
