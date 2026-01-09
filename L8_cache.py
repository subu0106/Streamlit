import streamlit as st
import time

st.title("Streamlit Caching Demo")

st.info("""
**Purpose of Caching:**
- Cache stores function results to avoid re-running expensive operations
- Improves app performance by reusing previously computed data
- Reduces load on databases, APIs, or computational resources

**Two Types of Caching:**
- `@st.cache_data` - For data (serializable objects like DataFrames, lists, dicts)
- `@st.cache_resource` - For resources (non-serializable objects like DB connections, file handlers)
""")

# SECTION 1: @st.cache_data
st.header("1. Cache Data (@st.cache_data)")

st.caption("""
**Use cache_data for:**
- Serializable data: DataFrames, lists, dictionaries, strings, numbers
- API responses, database query results, computations
- Data that can be safely copied and shared

**Key Features:**
- Creates a NEW copy of data for each user (thread-safe)
- Can set TTL (Time To Live) for automatic expiration
- Cache is shared globally across all users
""")

# cache_data is global and shared across all users
@st.cache_data(ttl=60)  # Cache expires after 60 seconds
def fetch_data():
    time.sleep(2)  # Simulate a time-consuming data fetching operation
    return {"data": [1, 2, 3, 4, 5]}

st.write("Fetching data...")
data = fetch_data()
st.write(data)

st.caption("First load takes 2 seconds. Subsequent loads are instant!")

with st.expander("How cache_data Works in Different Scenarios"):
    st.write("""
    **1. When Page is Refreshed:**
    - If within 60 seconds (TTL): Data loads instantly from cache
    - After 60 seconds: Function re-runs and cache refreshes
    - Try refreshing now - it should load instantly!

    **2. When Data is Modified:**
    - If you change the function code or its parameters, cache invalidates
    - Streamlit detects changes and re-runs the function
    - Cache is stored based on function inputs

    **3. Global Caching (Multiple Users):**
    - Cache is shared across ALL users of the app
    - If User A loads data, User B also gets cached result
    - All users share the same cache until TTL expires
    - This saves resources but means users see the same data

    **4. Thread Safety:**
    - Each user gets a COPY of the cached data
    - Users can modify their copy without affecting others
    """)

st.warning("Cache expires after 60 seconds (TTL). Wait 60s and refresh to see data reload!")


# SECTION 2: @st.cache_resource
st.header("2. Cache Resource (@st.cache_resource)")

st.caption("""
**Use cache_resource for:**
- Non-serializable resources: Database connections, file handlers, ML models
- Objects that should be shared as a SINGLE instance (not copied)
- Expensive-to-create resources that need to persist

**Key Features:**
- Creates a SINGLE shared instance (not thread-safe by default)
- All users share the SAME object
- No TTL by default (persists until app restart)
- Must manually handle thread safety if needed
""")

file_path = "example.txt"

@st.cache_resource
def get_file_handler():
    """Returns a single shared file handler across all users"""
    return open(file_path, "a+")  # Open file in append mode

st.write("Getting file handler...")
file_handler = get_file_handler()

st.caption("The file handler is created once and shared across all users!")

col1, col2 ,col3= st.columns(3)

with col1:
    if st.button("Write to File"):
        file_handler.write("New line added to the file.\n")
        file_handler.flush()  # Ensure data is written to disk
        st.success("Wrote a new line to the file!")

with col2:
    if st.button("Read the file"):
        file_handler.seek(0)  # Move to the start of the file
        content = file_handler.read()
        st.text_area("File Content:", content, height=150)

with col3:
    if st.button("Close File Handler"):
        file_handler.close()
        st.warning("File handler closed! Further operations will fail until app restart.")


with st.expander("How cache_resource Works"):
    st.write("""
    **1. Single Instance:**
    - File handler is created only once, no matter how many users
    - All users share the SAME file handler object

    **2. Resource Persistence:**
    - No TTL by default - resource persists until app restart
    - Useful for maintaining connections, loaded models, etc.

    **3. Thread Safety Warning:**
    - Since all users share the same object, be careful with mutations
    - File writes from multiple users can interleave
    - For production, add proper locking mechanisms

    **4. Resource Cleanup:**
    - Always close resources when done to prevent leaks
    - Consider using lifecycle hooks for cleanup
    """)

st.info("Best Practice: Always close file handlers and DB connections when the app stops to avoid resource leaks.")

st.caption("""
**When to use which:**
- Use `@st.cache_data` for DATA that can be copied (most common case)
- Use `@st.cache_resource` for RESOURCES that should be shared as single instance
""")
