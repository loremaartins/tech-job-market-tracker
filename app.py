import pandas as pd
import plotly.express as px
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Tech Job Market Tracker", page_icon="💼", layout="wide"
)


# Load data with cache
@st.cache_data
def load_data():
    df = pd.read_csv("jobs_data.csv")
    df["Date_Posted"] = pd.to_datetime(df["Date_Posted"])
    return df


df = load_data()

# Sidebar filters
st.sidebar.header("Filter Job Listings")

selected_seniority = st.sidebar.multiselect(
    "Seniority Level:",
    options=df["Seniority"].unique(),
    default=df["Seniority"].unique(),
)

selected_model = st.sidebar.multiselect(
    "Work Model:",
    options=df["Work_Model"].unique(),
    default=df["Work_Model"].unique(),
)

selected_stack = st.sidebar.multiselect(
    "Primary Tech Stack:",
    options=df["Primary_Stack"].unique(),
    default=df["Primary_Stack"].unique(),
)

# Apply filters
filtered_df = df[
    (df["Seniority"].isin(selected_seniority))
    & (df["Work_Model"].isin(selected_model))
    & (df["Primary_Stack"].isin(selected_stack))
]

# Main header
st.title("💼 Tech Job Market Intelligence Tracker")
st.markdown(
    "Interactive analytics dashboard exploring hiring trends, work models, in-demand tech stacks, and salary benchmarks."
)

# KPIs
total_jobs = len(filtered_df)
avg_salary = filtered_df["Salary_USD"].mean() if not filtered_df.empty else 0
remote_pct = (
    (len(filtered_df[filtered_df["Work_Model"] == "Remote"]) / total_jobs * 100)
    if total_jobs > 0
    else 0
)

col1, col2, col3 = st.columns(3)
col1.metric("Tracked Positions", f"{total_jobs}")
col2.metric("Average Annual Salary", f"$ {avg_salary:,.0f}")
col3.metric("Remote Opportunities", f"{remote_pct:.1f}%")

st.divider()

# Charts
if filtered_df.empty:
    st.warning("No job listings match the selected filters.")
else:
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        stack_counts = (
            filtered_df["Primary_Stack"].value_counts().reset_index()
        )
        stack_counts.columns = ["Primary_Stack", "Count"]
        fig_stack = px.bar(
            stack_counts,
            x="Primary_Stack",
            y="Count",
            color="Primary_Stack",
            title="Demand by Primary Tech Stack",
            text_auto=True,
        )
        st.plotly_chart(fig_stack, use_container_width=True)

    with chart_col2:
        model_counts = filtered_df["Work_Model"].value_counts().reset_index()
        model_counts.columns = ["Work_Model", "Count"]
        fig_model = px.pie(
            model_counts,
            names="Work_Model",
            values="Count",
            title="Distribution by Work Model",
            hole=0.4,
        )
        st.plotly_chart(fig_model, use_container_width=True)

    # Salary comparison by seniority
    salary_seniority = (
        filtered_df.groupby(["Seniority", "Work_Model"])["Salary_USD"]
        .mean()
        .reset_index()
    )
    fig_salary = px.bar(
        salary_seniority,
        x="Seniority",
        y="Salary_USD",
        color="Work_Model",
        barmode="group",
        title="Average Salary (USD) by Seniority & Work Model",
        text_auto=".2s",
    )
    st.plotly_chart(fig_salary, use_container_width=True)

    # Raw data explorer
    with st.expander("View Filtered Job Listings"):
        st.dataframe(filtered_df, use_container_width=True)
