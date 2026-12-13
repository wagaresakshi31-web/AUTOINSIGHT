import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AUTOINSIGHT | Sales Analytics",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0B1120, #172554);
    color: #FFFFFF;
}

h1 {
    color: #60A5FA;
    font-size: 38px !important;
    font-weight: 800;
}

h2, h3 {
    color: #93C5FD;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1E3A8A, #1D4ED8);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #3B82F6;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF;
    font-weight: bold;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

.stDownloadButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)


# Dark dashboard
st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: white;
}
[data-testid="stMetric"] {
    background: #172238;
    padding: 20px;
    border-radius: 12px;
}
h1, h2, h3 {
    color: #38BDF8;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🚗 AUTOINSIGHT")
st.caption("Smart Car Sales Analytics Dashboard")
st.caption("Interactive Analytics | Sales Performance | Company Insights | Fuel Trends")



# Load dataset
df = pd.read_csv("data/car_sales_analysis_dataset.csv")

# Sidebar
st.sidebar.title("Dashboard Filters")

companies = st.sidebar.multiselect(
    "Select Company",
    df["Company"].unique(),
    default=list(df["Company"].unique())
)

filtered_df = df[df["Company"].isin(companies)]

# KPI Cards
col1, col2, col3 = st.columns(3)

col1.metric("Total Cars", len(filtered_df))

col2.metric(
    "Average Selling Price",
    f"₹{filtered_df['Selling_Price'].mean():,.0f}"
)

col3.metric(
    "Average Mileage",
    f"{filtered_df['Mileage'].mean():.1f}"
)

st.divider()

# KPI Metrics

st.subheader("Sales Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Sales",
        f"₹ {filtered_df['Selling_Price'].sum():,.0f}"
    )

with col2:
    st.metric(
        "Total Cars Sold",
        len(filtered_df)
    )

with col3:
    st.metric(
        "Average Selling Price",
        f"₹ {filtered_df['Selling_Price'].mean():,.0f}"
    )

st.divider()


# Charts
left, right = st.columns(2)

with left:
    st.subheader("Sales by Company")
    fig1 = px.bar(
        filtered_df.groupby("Company")["Selling_Price"].sum()
        .reset_index(),
        x="Company",
        y="Selling_Price",
        template="plotly_dark",
        color="Selling_Price"
    )
    st.plotly_chart(fig1, use_container_width=True)

with right:
    st.subheader("Fuel Type Distribution")
    fig2 = px.pie(
        filtered_df,
        names="Fuel_Type",
        hole=0.5,
        template="plotly_dark"
    )
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Car Sales Data")
st.dataframe(filtered_df, use_container_width=True)

st.success("AUTOINSIGHT Dashboard Loaded Successfully!")

st.divider()

st.subheader("Complete Car Sales Data")

st.dataframe(
    filtered_df,
  width="stretch"
)

st.subheader("Download Your Data")

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="car_sales_report.csv",
    mime="text/csv"
)
