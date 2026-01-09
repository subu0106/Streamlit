import streamlit as st

st.title("My App")

# Fragments are a way to rerun only certain portions of your UI and better organize or seperate out code

@st.fragment()
def toggle_and_text():
    st.toggle("Toggle")
    st.text("Enter your feedback")

@st.fragment()
def filter_and_file():
    st.checkbox("Filter")
    st.selectbox("Select Option", ["A","B","C"])
    st.file_uploader("Upload File")
    st.slider("Select a value", 0,100,30)
    st.text_input("Enter your opinion")

toggle_and_text()
cols=st.columns(2)
st.button("Update")
filter_and_file()


with st.expander("Important Notes about Fragments"):
    st.subheader("What are Fragments?")
    st.markdown("""
    - Fragments allow you to **rerun only specific portions** of your UI instead of the entire script
    - Use `@st.fragment()` decorator to mark a function as a fragment
    - When a widget inside a fragment is interacted with, **only that fragment reruns**
    - Fragments help improve performance and better organize code
    """)

    st.divider()

    st.subheader("How Fragments Work in This App")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Fragment 1: toggle_and_text()**")
        st.markdown("""
        - Contains: Toggle, Text input
        - Interaction: Reruns only this fragment
        - Does NOT cause full app rerun
        """)

        st.markdown("**Fragment 2: filter_and_file()**")
        st.markdown("""
        - Contains: Checkbox, Selectbox, File uploader, Slider, Text input
        - Interaction: Reruns only this fragment
        - Does NOT cause full app rerun
        """)

    with col2:
        st.markdown("**Outside Fragments (Main App)**")
        st.markdown("""
        - Contains: Select dropdown, Update button
        - Interaction: Causes FULL app rerun
        - All fragments also rerun
        """)

    st.divider()

    st.subheader("Benefits of Using Fragments")
    st.markdown("""
    1. **Faster Performance:** Only reruns necessary code sections
    2. **Better Organization:** Separates independent UI sections
    3. **Improved UX:** Less flickering and faster updates
    4. **Isolated State:** Each fragment maintains its own state
    """)

    st.divider()

    st.subheader("Manual Rerun")
    st.code("st.rerun()", language="python")
    st.markdown("Use `st.rerun()` to manually trigger a full app rerun when needed")
