import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- Page Config ---------------- #
st.set_page_config(
    page_title="Telangana Education Trends",
    layout="wide"
)

st.title("📊 Telangana Education Trends Dashboard")
st.write(
    "Explore education statistics and trends across all Telangana districts."
)

# ---------------- Load Dataset ---------------- #
df = pd.read_csv("telangana_education_trends.csv")

# ---------------- Sidebar Filters ---------------- #
st.sidebar.header("Filters")

# District Filter
districts = df["District"].unique()
selected_districts = st.sidebar.multiselect(
    "Select District(s)", districts, default=districts
)

# Filter DataFrame
filtered_df = df[df["District"].isin(selected_districts)]

st.subheader("📄 Selected District Data")
st.dataframe(filtered_df)

# ---------------- Pass Percentage Bar Chart ---------------- #
st.subheader("📈 Pass Percentage by District")
fig_pass = px.bar(
    filtered_df,
    x="District",
    y="Pass_Percentage",
    color="Pass_Percentage",
    color_continuous_scale="Blues",
    labels={"Pass_Percentage": "Pass %"},
    height=400
)
st.plotly_chart(fig_pass, use_container_width=True)

# ---------------- Total Students Line Chart ---------------- #
st.subheader("👨‍🎓 Total Students by District")
fig_students = px.line(
    filtered_df,
    x="District",
    y="Total_Students",
    markers=True,
    labels={"Total_Students": "Total Students"}
)
st.plotly_chart(fig_students, use_container_width=True)

# ---------------- Gender Literacy Comparison ---------------- #
st.subheader("📝 Literacy Rate Comparison by Gender")
fig_lit = px.bar(
    filtered_df,
    x="District",
    y=["Male_Literacy", "Female_Literacy"],
    barmode="group",
    labels={"value": "Literacy %", "variable": "Gender"},
    height=400
)
st.plotly_chart(fig_lit, use_container_width=True)

# ---------------- Scatter Plot: Literacy vs Pass ---------------- #
st.subheader("🔍 Literacy vs Pass Percentage")
fig_scatter = px.scatter(
    filtered_df,
    x="Literacy_Rate",
    y="Pass_Percentage",
    color="District",
    size="Total_Students",
    hover_data=["District", "Male_Literacy", "Female_Literacy"],
    labels={"Literacy_Rate": "Overall Literacy %", "Pass_Percentage": "Pass %"},
    height=450
)
st.plotly_chart(fig_scatter, use_container_width=True)

st.write(
    "💡 This dashboard helps identify which districts are performing well "
    "and which districts need improvement in terms of literacy and student pass rates."
)

