import streamlit as st

st.set_page_config(page_title="Streamlit Complete Notes", layout="wide")

st.title("Streamlit Complete Notes (L1-L10)")
st.caption("A comprehensive guide covering all Streamlit lessons")

st.divider()

# Create tabs for each lesson
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10 = st.tabs([
    "L1: Basics",
    "L2: Charts",
    "L3: Forms",
    "L4: Session State",
    "L5: Callbacks",
    "L6: Layout",
    "L7: Widgets",
    "L8: Cache",
    "L9: Fragments",
    "L10: Multi-Page"
])

# ============================================
# L1: BASICS
# ============================================
with tab1:
    st.header("Lesson 1: Streamlit Basics")

    st.subheader("What is Streamlit?")
    st.markdown("""
    - Python UI framework for creating simple apps, interfaces, and dashboards
    - Easy to build web applications without frontend knowledge
    - Hot reloading: changes reflect automatically without server restart
    - Auto-rerun: Streamlit reruns the entire file from top to bottom on any interaction
    """)

    st.subheader("Running Streamlit")
    st.code("streamlit run main.py", language="bash")
    st.markdown("""
    - Default port: 8501
    - Select "Always rerun" option to auto-refresh on code changes
    - No need to stop and restart the server
    """)

    st.subheader("Basic Display Functions")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Text Display:**")
        st.code('''st.write("Hello World")
"Direct string output"
st.title("Title")
st.header("Header")
st.subheader("Subheader")
st.text("Simple text")
st.markdown("*Markdown*")
st.caption("Caption")
st.divider()  # Horizontal line''', language="python")

    with col2:
        st.markdown("**Code & Data:**")
        st.code('''st.code("print('Hello')")
st.json({"name": "Alice"})
st.latex(r"E=mc^2")

# Display images
st.image("path/to/image.jpg")''', language="python")

    st.subheader("Widgets")
    st.code('''# Button returns True when clicked
pressed = st.button("Press me")
print(pressed)  # Prints in terminal''', language="python")

# ============================================
# L2: CHARTS
# ============================================
with tab2:
    st.header("Lesson 2: DataFrames and Charts")

    st.subheader("DataFrames")
    st.code('''import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Name': ['Alice', 'Bob'],
    'Age': [24, 30]
})

st.dataframe(df)      # Interactive table
st.data_editor(df)    # Editable table
st.table(df)          # Static table''', language="python")

    st.subheader("Metrics")
    st.code('''st.metric(label="Total rows", value=len(df))
st.metric(label="Average age", value=df['Age'].mean())''', language="python")

    st.subheader("Charts")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Built-in Charts:**")
        st.code('''st.line_chart(data)
st.area_chart(data)
st.bar_chart(data)
st.scatter_chart(data)''', language="python")

    with col2:
        st.markdown("**Matplotlib:**")
        st.code('''import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot(data['A'])
st.pyplot(fig)''', language="python")

    st.subheader("Maps")
    st.code('''# Create map with lat/lon data
map_data = pd.DataFrame({
    'lat': [6.9271],
    'lon': [79.8612]
})
st.map(map_data)''', language="python")

    st.subheader("Random Data Generation")
    st.code('''np.random.rand(100)      # 0 to 1
np.random.randn(100)     # Normal distribution
np.random.randint(0,10,100)  # Random integers''', language="python")

# ============================================
# L3: FORMS
# ============================================
with tab3:
    st.header("Lesson 3: Forms and Input Widgets")

    st.subheader("Creating Forms")
    st.code('''from datetime import datetime

with st.form(key='sample_form'):
    name = st.text_input("Enter your name")
    age = st.number_input("Age", min_value=0, max_value=100)
    feedback = st.text_area("Feedback")

    dob = st.date_input("Date of Birth")
    time = st.time_input("Preferred time")

    choice = st.radio("Choose", ['Option 1', 'Option 2'])
    multi = st.multiselect("Select multiple", ['A', 'B', 'C'])
    gender = st.selectbox("Gender", ['Male', 'Female'])
    slider = st.slider("Range", 1, 9, 5)  # min, max, default

    checkbox = st.checkbox("I agree")
    toggle = st.checkbox("Dark theme")

    submit = st.form_submit_button("Submit")

    if submit:
        if not name or not feedback:
            st.error("Fill all required fields")
        else:
            st.success("Form submitted!")
            st.balloons()''', language="python")

    st.subheader("Other Buttons")
    st.code('''st.button("Click me")
st.link_button("Visit", url="https://google.com")
st.download_button("Download", data="content")''', language="python")

    st.info("Any user interaction triggers a full script rerun. Streamlit remembers widget values automatically.")

# ============================================
# L4: SESSION STATE
# ============================================
with tab4:
    st.header("Lesson 4: Session State")

    st.subheader("Why Session State?")
    st.markdown("""
    - Streamlit reruns the entire script on every interaction
    - Variables reset to initial values on each rerun
    - Session state persists data across reruns
    - Essential for counters, multi-step forms, and state management
    """)

    st.subheader("Using Session State")
    st.code('''import streamlit as st

# Initialize state
if "counter" not in st.session_state:
    st.session_state.counter = 0

# Modify state
if st.button("Increment"):
    st.session_state.counter += 1

if st.button("Reset"):
    st.session_state.counter = 0

# Display state
st.write(f"Counter: {st.session_state.counter}")''', language="python")

    st.subheader("Key Points")
    st.markdown("""
    - Always check if key exists before initializing
    - Use `st.session_state.key` or `st.session_state["key"]` syntax
    - State persists throughout the user session
    - Shared across all pages in multi-page apps
    """)

# ============================================
# L5: CALLBACKS
# ============================================
with tab5:
    st.header("Lesson 5: Callbacks")

    st.subheader("What are Callbacks?")
    st.markdown("""
    - Functions that run BEFORE the main script reruns
    - Attached to widgets using `on_click`, `on_change` parameters
    - Execute immediately when widget is interacted with
    - Useful for state changes and navigation
    """)

    st.subheader("Multi-Stage Form Example")
    st.code('''import streamlit as st

# Initialize state
if "stage" not in st.session_state:
    st.session_state.stage = 1
if "name" not in st.session_state:
    st.session_state.name = ""
if "age" not in st.session_state:
    st.session_state.age = ""

# Callback functions
def submit_callback():
    st.session_state.stage = 2

def back_callback():
    st.session_state.stage = 1

# Stage 1: Input form
if st.session_state.stage == 1:
    st.header("Enter Your Information")
    st.session_state.name = st.text_input("Name",
                            value=st.session_state.name)
    st.session_state.age = st.text_input("Age",
                            value=st.session_state.age)
    st.button("Submit", on_click=submit_callback)

# Stage 2: Display info
elif st.session_state.stage == 2:
    st.header("Your Information")
    st.write(f"Name: {st.session_state.name}")
    st.write(f"Age: {st.session_state.age}")
    st.button("Back", on_click=back_callback)''', language="python")

    st.info("Callbacks run BEFORE the script reruns, making them perfect for state transitions.")

# ============================================
# L6: LAYOUT
# ============================================
with tab6:
    st.header("Lesson 6: Layout Components")

    st.subheader("1. Sidebar")
    st.code('''st.sidebar.title("Menu")
option = st.sidebar.selectbox("Go to", ["Home", "About"])
st.sidebar.text_input("Enter name")''', language="python")

    st.subheader("2. Columns")
    st.code('''col1, col2 = st.columns(2)
with col1:
    st.header("Column 1")
with col2:
    st.header("Column 2")''', language="python")

    st.subheader("3. Tabs")
    st.code('''tab1, tab2, tab3 = st.tabs(["Tab 1", "Tab 2", "Tab 3"])
with tab1:
    st.write("Tab 1 content")
with tab2:
    st.write("Tab 2 content")''', language="python")

    st.subheader("4. Container")
    st.code('''with st.container(border=True):
    st.header("Bordered Container")
    st.write("Content inside container")''', language="python")

    st.subheader("5. Expander")
    st.code('''with st.expander("More Details"):
    st.write("Hidden content by default")''', language="python")

    st.subheader("6. Placeholder")
    st.code('''placeholder = st.empty()
placeholder.text("Initial text")
if st.button("Update"):
    placeholder.text("Updated!")''', language="python")

    st.subheader("7. Popover/Tooltip")
    st.code('''st.button("Hover", help="Tooltip text")''', language="python")

# ============================================
# L7: WIDGETS
# ============================================
with tab7:
    st.header("Lesson 7: Widgets Deep Dive")

    st.subheader("Widget IDs and Keys")
    st.markdown("""
    - Streamlit auto-generates IDs based on widget type and parameters
    - Duplicate parameters cause ID conflicts (ERROR!)
    - Use `key` parameter to differentiate widgets
    """)
    st.code('''st.button("ok")  # Auto-generated ID
st.button("ok", key="but2")  # Unique key required''', language="python")

    st.subheader("Dynamic Sliders")
    st.code('''# Initialize state
if "slider" not in st.session_state:
    st.session_state.slider = 25

# First slider controls second slider's min value
min_value = st.slider("Set minimum", 0, 50, 25)
st.slider("Slider", min_value=min_value, max_value=100,
          key="slider")

st.write(f"Value: {st.session_state.slider}")''', language="python")

    st.subheader("Conditional Widget Rendering")
    st.code('''# Initialize state
if "name_input" not in st.session_state:
    st.session_state.name_input = ""

# Show/hide widgets
if st.checkbox("View input field"):
    st.text_input("Name", key="name_input")

# Value persists even when hidden
st.write(f"Name: {st.session_state.name_input}")''', language="python")

    st.subheader("Widget Behavior")
    st.markdown("""
    1. **Automatic Reruns:** Interacting triggers full script rerun
    2. **State Persistence:** `key` parameter saves to session_state
    3. **Unique IDs:** Each widget needs unique ID
    4. **Return Values:** Widgets return current value
    5. **Dynamic Parameters:** Widget params can depend on other values
    """)

# ============================================
# L8: CACHE
# ============================================
with tab8:
    st.header("Lesson 8: Caching")

    st.subheader("Why Cache?")
    st.markdown("""
    - Avoid re-running expensive operations
    - Improve app performance
    - Reduce load on databases/APIs
    - Two types: `@st.cache_data` and `@st.cache_resource`
    """)

    st.subheader("1. Cache Data (@st.cache_data)")
    st.markdown("**Use for:** Serializable data (DataFrames, lists, dicts)")
    st.code('''import time

@st.cache_data(ttl=60)  # TTL = 60 seconds
def fetch_data():
    time.sleep(2)  # Expensive operation
    return {"data": [1, 2, 3, 4, 5]}

data = fetch_data()  # First call: 2 seconds
# Subsequent calls: Instant (within 60s)''', language="python")

    st.markdown("""
    **Features:**
    - Creates NEW copy for each user (thread-safe)
    - Supports TTL (Time To Live)
    - Cache shared globally across users
    - Each user gets their own copy
    """)

    st.subheader("2. Cache Resource (@st.cache_resource)")
    st.markdown("**Use for:** Non-serializable resources (DB connections, file handlers, ML models)")
    st.code('''@st.cache_resource
def get_file_handler():
    return open("file.txt", "a+")

file_handler = get_file_handler()  # Single shared instance
file_handler.write("New line\\n")
file_handler.flush()''', language="python")

    st.markdown("""
    **Features:**
    - Creates SINGLE shared instance (NOT thread-safe by default)
    - All users share SAME object
    - No TTL by default (persists until restart)
    - Must handle thread safety manually
    """)

    st.subheader("Comparison Table")
    comparison = {
        "Feature": ["Use Case", "Data Type", "Sharing", "Thread Safety", "TTL"],
        "@st.cache_data": ["Data", "Serializable", "Copies", "Yes", "Yes"],
        "@st.cache_resource": ["Resources", "Non-serializable", "Single instance", "No", "No"]
    }
    st.table(comparison)

# ============================================
# L9: FRAGMENTS
# ============================================
with tab9:
    st.header("Lesson 9: Fragments")

    st.subheader("What are Fragments?")
    st.markdown("""
    - Rerun only specific portions of UI instead of entire script
    - Use `@st.fragment()` decorator
    - Improve performance by reducing unnecessary reruns
    - Better code organization
    """)

    st.subheader("Example")
    st.code('''@st.fragment()
def toggle_and_text():
    st.toggle("Toggle")
    st.text_input("Feedback")

@st.fragment()
def filter_section():
    st.checkbox("Filter")
    st.selectbox("Select", ["A", "B", "C"])
    st.slider("Value", 0, 100, 30)

# Call fragments
toggle_and_text()
st.button("Update")  # Outside fragment - full rerun
filter_section()''', language="python")

    st.subheader("How It Works")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Inside Fragment:**")
        st.markdown("""
        - Interacting with widget reruns ONLY that fragment
        - Other fragments and main app don't rerun
        - Faster, less flickering
        """)

    with col2:
        st.markdown("**Outside Fragment:**")
        st.markdown("""
        - Interacting causes FULL app rerun
        - All fragments also rerun
        - Traditional Streamlit behavior
        """)

    st.subheader("Benefits")
    st.markdown("""
    1. **Faster Performance:** Only reruns necessary code
    2. **Better Organization:** Separates independent UI sections
    3. **Improved UX:** Less flickering, faster updates
    4. **Isolated State:** Each fragment maintains own state
    """)

    st.subheader("Manual Rerun")
    st.code("st.rerun()  # Force full app rerun", language="python")

# ============================================
# L10: MULTI-PAGE APPS
# ============================================
with tab10:
    st.header("Lesson 10: Multi-Page Apps")

    st.subheader("Folder Structure")
    st.code('''L10_multi_pages/
├── Home.py              # Main entry point
└── pages/               # Pages directory
    ├── 1_Page1.py       # First page
    └── 2_Page2.py       # Second page''', language="text")

    st.subheader("File Naming Convention")
    st.markdown("""
    **Format:** `number_PageName.py`

    - Number prefix controls order in navigation
    - Underscore separates number from name
    - Number is hidden in UI, only name is shown
    - Files auto-detected and added to navigation

    **Examples:**
    - `1_Page1.py` displays as "Page1"
    - `2_About.py` displays as "About"
    """)

    st.subheader("Example Pages")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Home.py:**")
        st.code('''import streamlit as st

st.title("Home")
st.write("Welcome!")''', language="python")

    with col2:
        st.markdown("**pages/1_Page1.py:**")
        st.code('''import streamlit as st

st.title("Page 1")
st.text_input("Name")''', language="python")

    st.subheader("Navigation")
    st.markdown("""
    - Automatic sidebar navigation menu
    - Pages listed in order by number prefix
    - Click page name to navigate
    - Current page highlighted
    """)

    st.subheader("Session State Across Pages")
    st.markdown("""
    - Session state is shared across ALL pages
    - Set value on one page, access on another
    - Persists during entire user session
    """)
    st.code('''# On Page 1
st.session_state.user_name = "John"

# On Page 2
st.write(f"Welcome {st.session_state.user_name}")''', language="python")

    st.subheader("Running Multi-Page Apps")
    st.code("streamlit run Home.py", language="bash")

    st.subheader("Best Practices")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Do:**")
        st.markdown("""
        - Use clear, descriptive page names
        - Number pages in logical order
        - Keep related functionality together
        - Use session state to share data
        """)

    with col2:
        st.markdown("**Avoid:**")
        st.markdown("""
        - Too many pages (confusing)
        - Special characters in names
        - Duplicate number prefixes
        - Deeply nested structures
        """)

st.divider()

# ============================================
# SUMMARY
# ============================================
with st.expander("Quick Reference Summary"):
    st.subheader("Streamlit Cheat Sheet")

    summary_col1, summary_col2 = st.columns(2)

    with summary_col1:
        st.markdown("""
        **Basic Commands:**
        - `st.write()` - Display anything
        - `st.title()`, `st.header()`, `st.subheader()`
        - `st.text()`, `st.markdown()`, `st.code()`
        - `st.divider()` - Horizontal line

        **Data Display:**
        - `st.dataframe()` - Interactive table
        - `st.table()` - Static table
        - `st.metric()` - Metric display
        - `st.json()` - JSON display

        **Charts:**
        - `st.line_chart()`, `st.bar_chart()`
        - `st.area_chart()`, `st.scatter_chart()`
        - `st.map()` - Map display

        **Widgets:**
        - `st.button()`, `st.checkbox()`
        - `st.text_input()`, `st.number_input()`
        - `st.selectbox()`, `st.multiselect()`
        - `st.slider()`, `st.radio()`
        """)

    with summary_col2:
        st.markdown("""
        **Layout:**
        - `st.sidebar` - Sidebar components
        - `st.columns()` - Column layout
        - `st.tabs()` - Tab navigation
        - `st.container()` - Grouped content
        - `st.expander()` - Collapsible section

        **State Management:**
        - `st.session_state` - Persistent state
        - `on_click`, `on_change` - Callbacks

        **Performance:**
        - `@st.cache_data` - Cache data
        - `@st.cache_resource` - Cache resources
        - `@st.fragment()` - Partial reruns

        **Forms:**
        - `st.form()` - Form container
        - `st.form_submit_button()` - Submit

        **Multi-Page:**
        - Create `pages/` directory
        - Name files: `number_PageName.py`
        - Run: `streamlit run Home.py`
        """)

st.success("Notes created successfully! Use the tabs above to navigate through all lessons.")
