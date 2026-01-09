import streamlit as st 

# Side bar
st.sidebar.title("Menu")
st.sidebar.header("Navigation")
option = st.sidebar.selectbox(
    "Go to",
    ("Home", "About", "Contact")
)
st.sidebar.write(f"You selected: {option}")
sidebar_input= st.sidebar.text_input("Enter your name!")

if option == "Home":
    st.title("Welcome to the Home Page")
    st.write("This is the main content of the home page.")

    # Tabs
    tab1, tab2, tab3 = st.tabs(["Tab 1", "Tab 2","Tab 3"])
    with tab1:
        st.header("This is Tab 1")
        st.write("Content for Tab 1 goes here.")
    with tab2:
        st.header("This is Tab 2")
        st.write("Content for Tab 2 goes here.")
    with tab3:
        st.header("This is Tab 3")
        st.write("Content for Tab 3 goes here.")



elif option == "About":
    st.title("About Us")
    st.write("This page contains information about us.")

    # Columns
    col1, col2 = st.columns(2)
    with col1:
        st.header("Column 1")
        st.write("Content for column 1 goes here.")
    with col2:
        st.header("Column 2")
        st.write("Content for column 2 goes here.")
    
    # Placeholder
    placeholder = st.empty()
    placeholder.text("This is a placeholder text.")
    if st.button("Update Placeholder"):
        placeholder.text("The placeholder text has been updated!")

    # Expander
    with st.expander("More About Us"):
        st.write("Here is some more information about us that is hidden by default.")
        st.write("You can view these details by expanding.")   

    # Popover - tooltip
    st.button("Hover over me", help="This is a tooltip popover providing more information.")


elif option == "Contact":
    st.title("Contact Us")
    st.write("This page contains our contact information.")

    # Container - bordered box
    with st.container(border=True):
        st.header("Get in Touch")
        st.write("Feel free to reach out to us through the following methods:")
        st.write("- Email: subu@gmail.com")
        st.write("- Phone: +1234567890")

    # forms
    with st.form(key="my_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        submit_button = st.form_submit_button(label="Submit")

    if submit_button:
        st.success(f"Submitted: {name}, {email}")


st.write(f"Thank you for visiting our app {sidebar_input} !")