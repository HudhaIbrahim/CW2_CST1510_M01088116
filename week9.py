import streamlit as st

st.title("Hi, I am Hudha")
st.header("This is my first Streamlit app!")
st.subheader("I am learning Streamlit for building web apps in Python.")
st.text("Streamlit makes it easy to create and share beautiful, custom web apps for machine learning and data science.")
st.markdown("### Markdown Example\nYou can use **Markdown** to format your text. Here is a [link to Streamlit documentation](https://docs.streamlit.io/).")
st.markdown("**Bold** and *Italic* `text example`.")
st.caption("This is a caption for an image or a chart.")
st.text("Streamlit supports various text elements to enhance your app's appearance.")

# Change background color
st.markdown(
    """
    <style>
    .stApp {
        background-color: #5E1037;
    }
    </style>
    """,
    unsafe_allow_html=True
)


import pandas as pd
df = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "age": [24, 30, 22],
})
st.dataframe(df)

st.divider()
st.image(
    r"C:\Users\dell\Desktop\uni\PROGRAMMING RESOURCES\WORKSHOP\cat.webp",
    caption="This is an example image.",
    use_container_width=True
)

st.divider()
import numpy as np
data = pd.DataFrame(
    np.random.randn(10, 3),
    columns=['a', 'b', 'c']
)
st.line_chart(data)
st.dataframe(data)

st.divider()
st.title("Basic Widgets in Streamlit")
st.header("Button & text input example")
name = st.text_input("Enter your name:")
if st.button("Say Hello"):
    if name:
        st.success(f"Hello, {name}!")
    else:
        st.error("Please enter your name.")

st.divider()
st.header("Numeric input & Slider example")
age = st.number_input("Enter your age:", min_value=0, max_value=120, value=25)
st.write(f"You are {age} years old.")
st.slider("Pick a value:", 0, 100, 50, key="Slider example") # default value is 50, min is 0, max is 100

st.divider()
st.header("Selectbox & Multiselect example")
colour = st.selectbox("Select your favorite color:", ["Red", "Purple", "Blue", "Yellow"])
options = st.multiselect("Chose your favourite fruit:", ["Apple", "Banana", "Mango", "Orange"])
st.write(f"Your favorite color is {colour}.")
st.write(f"Your favorite fruit is {options}.")

st.divider()
st.header("Booleans and dates")
agree = st.checkbox("I agree to the terms")
if agree:
    st.info("Thanks for agreeing. ")

date = st.date_input("Pick a date")
st.write("Chosen date:", date)

st.divider()
st.title("3. Charting with Streamlit")
st.header("Line, area and bar chart examples")

#Fake time series data
data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)

st.subheader("Line Chart")
st.line_chart(data)

st.subheader("Area Chart")
st.area_chart(data)

st.subheader("Bar Chart")
st.bar_chart(data)

st.divider()
st.header("Scatter and map chart examples")
#Fake data for scatter and map
scatter_data = pd.DataFrame(
    np.random.randn(100, 3) ,
    columns=['X', 'Y', 'size']
)
st.subheader("Scatter Chart")
st.scatter_chart(scatter_data, x='X', y='Y', size='size')

#Map (requires latitude and longitude columns)
st.subheader("Map Chart")
map_data = pd.DataFrame({
    'lat': 51.5 + np.random.randn(100)*0.01,
    'lon': -0.12 + np.random.randn(100)*0.01,
})
st.map(map_data)

st.divider()
#Altair example
import altair as alt
st.header("Altair example")
chart = (
    alt.Chart(data.reset_index())
    .mark_line()
    .encode(
        x="index",
        y="A",
    )
 )
st.altair_chart(chart, use_container_width=True)

# st.divider()
# st.title("Layout: sidebars, columns, and sections")
# Creat layout_demo.py:

# st.set_page_config(page_title="Layout Demo", layout="wide")


