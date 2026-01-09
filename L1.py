# Streamlit - 
# Python UI framework, simple apps generation, Interfaces, dashboards
# Running command "streamlit run main.py"
# running port commonly 8501
# hot reloading - no need to stop and run the server, can easily refresh the page, and can see the changes
# if we select always rerun option in the page, then refreshing also not needed
# anytime if anything is rewritten the streamlit rerun the entire file from top to bottom

import streamlit as st
import os 

st.write("Hello World 12345!") # this is used to add anything in the webapp

"Nice to see you!!!"  # we can write anything that we want to show without even any commands

pressed = st.button("Press me") # it will show the button in page
print(pressed) # it will print whether it is being pressed in the terminal by true/false

st.title("Title")
st.header("Header")
st.subheader("Subheader")
st.text("This is a simple text")
st.markdown("This is a *markdown heading*")
st.code("print('Hello, Streamlit!')")
st.json({"name": "Alice", "age": 30, "city": "New York"})
code = """
def greet(name):
    return f"Hello, {name}!"
"""
st.code(code)
st.latex(r"E=mc^2")
st.caption("This is a caption")
st.divider() # a single line
st.image(os.path.join(os.getcwd(), "static", "images.jpeg"))

