text=input("enter the word")
text=text.lower();
text=text.replace(" ","");
revt=text[::-1]
if revt==text:
    print(revt)
    print("valid palindrome")
else:
    print(revt)
    print("invalid palindrome")
    
    
