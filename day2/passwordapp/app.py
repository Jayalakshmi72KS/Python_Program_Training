import streamlit as st 

st.title("Password Analyser")

password=st.text_input("enter password",type="password")

#st.button("validate")
if st.button("validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
    if len(password)>=8 and upper and lower and special and digit:
        st.success("Strong Password.. Thank you")
    else:
        st.error("Invalid Password")
        
        if len(password)<8:
            st.write("password must contain atleast 8 characters")
        if not upper:
            st.write("password must contain atleast upper characters")
        if not lower:
            st.write("password must contain atleast lower characters")
        if not digit:
            st.write("password must contain atleast digit characters")
        if not special:
            st.write("password must contain atleast special characters")