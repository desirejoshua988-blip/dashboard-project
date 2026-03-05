import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Simple Data Dashboard")

st.write("Upload a CSV file to visualize your data")

# File uploader
uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    
    # Read data
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    # Column selection
    numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns

    if len(numeric_columns) > 0:

        column = st.selectbox("Select column to analyze", numeric_columns)

        st.subheader("Statistics")
        st.write(df[column].describe())

        # Plot
        fig, ax = plt.subplots()
        ax.hist(df[column], bins=20)
        ax.set_title(f"Distribution of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")

        st.pyplot(fig)

    else:
        st.write("No numeric columns found in dataset.")