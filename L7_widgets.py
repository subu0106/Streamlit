import streamlit as st

st.title("Streamlit Widgets Demo")

st.info("""
**What are Widgets?**
- Interactive UI elements that accept user input (buttons, sliders, text inputs, etc.)
- Automatically trigger app reruns when user interacts with them
- Store their values in session_state for persistence across reruns
- Enable dynamic, interactive applications
""")

st.divider()

# SECTION 1: Widget Keys and IDs
st.header("Widget Keys and Unique IDs")

st.caption("""
**How Widget IDs Work:**
- Streamlit auto-generates an ID for each widget based on its type and parameters
- If two widgets have identical parameters, they'll have the same ID (ERROR!)
- Solution: Provide a unique `key` parameter to differentiate them
""")

# id is generated with the parameter values,
# if two have same parameters then it will have same id, at that time we need to give key value
st.button("ok")  # First button - auto-generated ID
# If you uncomment the line below without a key, you'll get an error:
# "Multiple elements with the same type and parameters will cause this error."
st.button("ok", key="but2")  # Second button - needs unique key

st.caption("Both buttons have the same label but different keys, so no conflict!")


# SECTION 2: Sliders with Session State
st.header("Sliders and Dynamic Values")

st.caption("""
**Purpose of Sliders:**
- Allow users to select numeric values within a range
- Useful for filtering data, adjusting parameters, or setting thresholds
- Can have dynamic min/max values based on other inputs

**How Session State Works with Sliders:**
- `key` parameter links the slider to session_state
- Value persists across reruns (doesn't reset to default)
- Can be accessed via `st.session_state.slider` or `st.session_state["slider"]`
""")

# Initialize slider value in session state (prevents reset on rerun)
if "slider" not in st.session_state:
    st.session_state.slider = 25

# First slider: Sets the minimum value for the second slider
min_value = st.slider("Set the minimum value", 0, 50, 25)
st.caption("This slider controls the minimum value of the slider below")

# Second slider: Uses dynamic min_value from first slider
st.slider("Slider", min_value=min_value, max_value=100, key="slider")
st.write("Slider value: ", st.session_state.slider)

st.caption("""
**What's Happening Here:**
- The first slider sets a minimum value (0-50, default 25)
- The second slider's range starts at that minimum value
- Try moving the first slider and see how it affects the second slider's range!
- The second slider's value is stored in session_state and persists across interactions
""")


# SECTION 3: Conditional Widgets
st.header("Conditional Widget Rendering")

st.caption("""
**Conditional Display:**
- Widgets can be shown/hidden based on user actions
- Checkbox returns True when checked, False when unchecked
- Input values persist in session_state even when widgets are hidden
""")

# Initialize input values in session state
if "name_input" not in st.session_state:
    st.session_state.name_input = ""

if "age_input" not in st.session_state:
    st.session_state.age_input = 0

# Checkbox controls visibility of input fields
if st.checkbox("View the input field"):
    st.text_input("Enter your name", key="name_input")
    st.number_input("Enter your age", min_value=0, key="age_input")  # min_value=0 keeps it as integer
    st.caption("Try unchecking the box - your input values will be remembered!")

# Display values (even when inputs are hidden)
st.write(f"Hi {st.session_state.name_input} You are {st.session_state.age_input} years old")

st.caption("""
**Key Takeaway:**
- Input fields are only visible when checkbox is checked
- Values remain in session_state even when widgets are hidden
- This allows for multi-step forms and conditional UIs
""")

with st.expander("Widget Summary"):
    st.write("""
    **Widget Behavior:**
    1. **Automatic Reruns**: Interacting with any widget triggers a full script rerun
    2. **State Persistence**: Using `key` parameter saves values to session_state
    3. **Unique Identification**: Each widget needs a unique ID (auto-generated or via `key`)
    4. **Return Values**: Widgets return their current value (e.g., button returns True/False)
    5. **Dynamic Behavior**: Widget parameters can depend on other widget values

    **Common Widget Types:**
    - `st.button()` - Clickable button (returns True when clicked)
    - `st.slider()` - Numeric slider with range
    - `st.text_input()` - Single-line text entry
    - `st.number_input()` - Numeric input with increment/decrement
    - `st.checkbox()` - Toggle checkbox (returns True/False)
    - `st.selectbox()` - Dropdown selection
    - `st.radio()` - Radio button selection
    """)
