import streamlit as st
st.title("registration form")
name=st.text_input("Name")
email=st.text_input("Email")
age=st.number_input("age",min_value=1,max_value=100)

