import streamlit as st
st.title("TrueCheckAI")
uploaded_file = st.file_uploader("Upload an image")
if uploaded_file is not None:
    st.image(uploaded_file)
    st.write("File Uploaded Successfully")
