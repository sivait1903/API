import streamlit as st

st.title("My First Streamlit App")
st.write("Hello, welcome to my first Streamlit application!")


name=st.text_input("Enter your name:")
st.write(f"Hello, {name}! Nice to meet you.")

age=st.number_input("Enter your age:")
st.write(f"You are {age} years old.")

if st.button("Submit"):
    st.write(f"Thank you, {name}. Your age is recorded as {age}.")

number=st.slider("Select a number:", -10, 100)
st.write(f"You selected the number: {number}")

city=st.selectbox("Select your city:", ["New York", "Los Angeles", "Chicago", "Houston", "Virginia"])
st.write(f"You selected: {city}")

agree=st.checkbox("I agree to the terms and conditions.")
if agree:
    st.write("Thank you for agreeing to the terms and conditions.")

st.success("This is a success message!")
st.info("This is an informational message.")
st.warning("This is a warning message.")
st.error("This is an error message.")

