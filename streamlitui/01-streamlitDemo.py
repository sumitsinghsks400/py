import streamlit as st
st.title("Welcome to Streamlit Demo")
st.write("this is my first demo")
st.write("this is my second demo")
st.header("this is my first demo")
st.header("this is my second demo")


name = st.text_input("Enter your name")
email = st.text_input("Enter your email")

course = st.selectbox("Select course",("java","python","php"))
uploaded_file = st.file_uploader("Upload your file", type=["csv"])

if st.button("submited"):
    st.write("given name: " ,name)
    st.write( "given email: ",email)
    st.write("given course: ",course)

    if uploaded_file is not None:
        st.success("Successfully submitted")
        st.write(uploaded_file)



