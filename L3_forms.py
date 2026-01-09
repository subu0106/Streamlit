import streamlit as st 
import pandas as pd
from datetime import datetime 

st.title("Streamlit Forms")
min_date =datetime(1990,1,1)
max_date=datetime.now()

with st.form(key='sample_form'):
    name=st.text_input("Enter your name: ")
    age=st.number_input("Enter your age:", min_value=0, max_value=100, step=1)
    feedback=st.text_area("Give your feedback")

    dob=st.date_input("Enter your Date of Birth",max_value=max_date, min_value=min_date)
    time=st.time_input("Enter your preferred time: ")

    choice=st.radio("Choose an option ", ['Option 1', 'Option 2', 'Option 3'])
    multi_choice=st.multiselect("Select multiple options: ", ['Option A', 'Option B', 'Option C', 'Option D'])
    gender=st.selectbox("Select your gender: ",['Male', 'Female','Other'])
    slider = st.slider("Select a range", 1, 9, 5) # 1-9 range, default is 5
    checkbox=st.checkbox("I have subscribed this")
    toggle_value=st.checkbox("Dark theme selected")

    submit_button=st.form_submit_button(label="Submit")
    if submit_button:
        if (
            not name or not feedback or not multi_choice or not checkbox
        ):
            st.error("Please fill in all required fields before submitting.")
        else:
            st.success("Form submitted successfully!")
            st.balloons()
            st.write("### INFO")
            st.write(f"Name: {name}")
            st.write(f"Age: {age}")
            st.write(f"Feedback: {feedback}")
            st.write(f"Date of Birth: {dob}")
            st.write(f"Preferred Time: {time}")
            st.write(f"Chosen Option: {choice}")
            st.write(f"Multiple Choices: {multi_choice}")

# Any user interaction (button, slider, form submit, etc.) Triggers a full script rerun. Streamlit then remembers widget values automatically
if st.button("click me"):
    st.write(f"Hello {name}")

st.link_button(label="Visit this page", url="https://www.google.com/")
st.download_button(label="You can download here", data="static/images.jpeg")