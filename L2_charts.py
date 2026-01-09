import streamlit as st 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("Streamlit DataFrame and Chart Example")
st.subheader('Dataframe')
# Create a sample DataFrame
data ={
    'Name':['Alice', 'Bob', 'Charlie', 'David'],
    'Age':[24, 30, 22, 35],
    'City':['New York', 'Los Angeles', 'Chicago', 'Houston'],
    'Occupation' : ['Engineer', 'Doctor', 'Artist', 'Lawyer']
}

df = pd.DataFrame(data)
st.dataframe(df)

st.subheader("Data Editor")
st.data_editor(df)

st.subheader('Static table')
st.table(df)

st.metric(label="Total rows", value=len(df))
st.metric(label="Average age", value=round(df['Age'].mean(),1))

# Create a sample DataFrame for charting
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['A', 'B', 'C']
)
st.subheader('Line Chart')
st.line_chart(chart_data)

st.subheader('Area Chart')
st.area_chart(chart_data)

st.subheader('Bar Chart')
st.bar_chart(chart_data)

st.subheader('Pyplot Chart')
fig,ax = plt.subplots()
ax.plot(chart_data['A'],label='A')
ax.plot(chart_data['B'],label='B')
ax.plot(chart_data['C'],label='C')
ax.set_title("Pyplot Line Chart")
ax.legend()
st.pyplot(fig)


scatter_data = pd.DataFrame({
    'x' : np.random.randn(100),
    'y' : np.random.randn(100)}
)
# np.random.rand(100) → Generates 100 random floating-point values between 0 and 1

# np.random.randn(100) → Generates 100 random values from a normal (Gaussian) distribution

# np.random.randint(0, 10, 100) → Generates 100 random integers from 0 up to (but not including) 10

st.subheader('Scatter Plot')
st.scatter_chart(scatter_data)

st.subheader("Map")
map_data = pd.DataFrame(
    # Create a DataFrame with 1000 random latitude and longitude points
    # np.random.randn(1000, 2) → random values
    # / [50, 50] → reduces spread
    # + [37.76, -122.4] → centers points around San Francisco
    np.random.randn(1000, 2) / [50, 50] + [6.9271, 79.8612],
    columns=['lat', 'lon']
)
st.map(map_data)