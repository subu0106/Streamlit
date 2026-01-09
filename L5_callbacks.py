# callbacks run before the other scripts in rerun

import streamlit as st

# Initialize session state
if "stage" not in st.session_state:
    st.session_state.stage = 1
if "name" not in st.session_state:
    st.session_state.name = ""
if "age" not in st.session_state:
    st.session_state.age = ""

# Callback to move to stage 2 after submit
def submit_callback():
    st.session_state.stage = 2

# Callback to go back to stage 1
def back_callback():
    st.session_state.stage = 1

# Stage 1: Input form
if st.session_state.stage == 1:
    st.header("Enter Your Information")

    st.session_state.name = st.text_input("Name", value=st.session_state.name)
    st.session_state.age = st.text_input("Age", value=st.session_state.age)

    st.button("Submit", on_click=submit_callback)
    

# Stage 2: Display information
elif st.session_state.stage == 2:
    st.header("Your Information")

    st.write(f"**Name:** {st.session_state.name}")
    st.write(f"**Age:** {st.session_state.age}")

    st.button("Back", on_click=back_callback)