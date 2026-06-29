import json as j
list_data={}
num_entry=int(input("enter how many item to cart"))
for i in range(num_entry):
    key=input("enter the item name: ")
    value=int(input("enter the value of item: "))
    list_data[key]=value
j_output=j.dumps(list_data)
print("dictionary: ",j_output)
