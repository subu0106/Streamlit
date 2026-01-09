# When we press the button, as it rerun the entire script, when we do incremental things from a fixed values, it wont change as again the variable come to initial value
# So here comes the session state

import streamlit as st

if "counter" not in st.session_state:
    st.session_state.counter = 0

if st.button("Increment counter"):
    st.session_state.counter += 1

if st.button("Reset"):
    st.session_state.counter = 0

st.write(f"Counter value: {st.session_state.counter}")
