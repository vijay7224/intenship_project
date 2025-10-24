import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Title
st.title("📊 Sales Data Dashboard")

# Upload CSV file
uploaded_file = st.file_uploader("Upload your sales data CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Convert date column
    df['Date'] = pd.to_datetime(df['Date'])

    # Sidebar filters
    st.sidebar.header("Filters")
    region = st.sidebar.multiselect("Select Region", df['Region'].unique(), default=df['Region'].unique())
    product = st.sidebar.multiselect("Select Product", df['Product'].unique(), default=df['Product'].unique())

    # Apply filters
    filtered_df = df[(df['Region'].isin(region)) & (df['Product'].isin(product))]

    st.write("### Filtered Data", filtered_df)

    # Monthly Sales Trend
    monthly_sales = filtered_df.groupby(pd.Grouper(key='Date', freq='M'))['Sales'].sum().reset_index()

    fig, ax = plt.subplots()
    ax.plot(monthly_sales['Date'], monthly_sales['Sales'], marker='o', color='b')
    ax.set_title("Monthly Sales Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales")
    st.pyplot(fig)

    # Region-wise Sales
    st.write("### Region-wise Sales")
    fig2, ax2 = plt.subplots()
    sns.barplot(x='Region', y='Sales', data=filtered_df, estimator=sum, ax=ax2)
    st.pyplot(fig2)

    # Product-wise Profit
    st.write("### Product-wise Profit")
    fig3, ax3 = plt.subplots()
    sns.barplot(x='Product', y='Profit', data=filtered_df, estimator=sum, ax=ax3)
    st.pyplot(fig3)

    # Summary
    st.write("### Summary Statistics")
    st.write(filtered_df.describe())

else:
    st.info("Please upload a CSV file to begin.")
