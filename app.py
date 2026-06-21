import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Care Transition Efficiency Analytics",
    layout="wide"
)

# Load Data
df = pd.read_csv("care_pipeline_final.csv")

df["Date"] = pd.to_datetime(df["Date"])

# Sidebar
st.sidebar.title("Filters")

start_date = st.sidebar.date_input(
    "Start Date",
    df["Date"].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["Date"].max()
)

filtered_df = df[
    (df["Date"] >= pd.to_datetime(start_date)) &
    (df["Date"] <= pd.to_datetime(end_date))
]

# Title
st.title("Care Transition Efficiency & Placement Outcome Analytics")

# KPIs
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Apprehended",
        int(filtered_df["Apprehended"].sum())
    )

with col2:
    st.metric(
        "Total Transferred",
        int(filtered_df["Transferred"].sum())
    )

with col3:
    st.metric(
        "Total Discharged",
        int(filtered_df["Discharged"].sum())
    )

col4, col5 = st.columns(2)

with col4:
    st.metric(
        "Avg Transfer Efficiency (%)",
        round(filtered_df["Transfer_Efficiency"].mean(),2)
    )

with col5:
    st.metric(
        "Avg Discharge Effectiveness (%)",
        round(filtered_df["Discharged_Effectiveness"].mean(),2)
    )

# Transfer Efficiency
st.subheader("Transfer Efficiency Trend")

fig = px.line(
    filtered_df,
    x="Date",
    y="Transfer_Efficiency"
)

st.plotly_chart(fig,use_container_width=True)

# Discharge Effectiveness
st.subheader("Discharge Effectiveness Trend")

fig = px.line(
    filtered_df,
    x="Date",
    y="Discharged_Effectiveness"
)

st.plotly_chart(fig,use_container_width=True)

# Backlog
st.subheader("Backlog Trend")

fig = px.line(
    filtered_df,
    x="Date",
    y="Backlog"
)

st.plotly_chart(fig,use_container_width=True)

# Net Accumulation
st.subheader("Net Accumulation")

fig = px.line(
    filtered_df,
    x="Date",
    y="Net_Accumulation"
)

st.plotly_chart(fig,use_container_width=True)

# Monthly Summary
st.subheader("Monthly Summary")

monthly = filtered_df.copy()

monthly["Month"] = monthly["Date"].dt.to_period("M").astype(str)

monthly_summary = monthly.groupby("Month")[
    ["Apprehended","Transferred","Discharged"]
].sum().reset_index()

fig = px.bar(
    monthly_summary,
    x="Month",
    y=["Apprehended","Transferred","Discharged"],
    barmode="group"
)

st.plotly_chart(fig,use_container_width=True)

# Bottleneck Days
st.subheader("Bottleneck Analysis")

critical_days = filtered_df[
    filtered_df["Net_Accumulation"] > 0
]

st.write(
    "Critical Bottleneck Days:",
    len(critical_days)
)

st.dataframe(
    critical_days[
        ["Date","Apprehended","Discharged","Net_Accumulation"]
    ]
)
