import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="NetPilot-AI Dashboard",
    layout="wide"
)

st.title("🚀 NetPilot-AI Dashboard")

# Load monitoring data
df = pd.read_csv("datasets/network_metrics.csv")

# Latest metrics
latest = df.iloc[-1]

cpu = latest["cpu_percent"]
memory = latest["memory_percent"]
latency = latest["latency_ms"]
bytes_sent = latest["bytes_sent"]
bytes_received = latest["bytes_received"]

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("CPU %", round(cpu, 2))
col2.metric("Memory %", round(memory, 2))
col3.metric("Latency (ms)", round(latency, 2))
col4.metric("Bytes Received", int(bytes_received))

st.divider()

# AI Decision
st.subheader("🤖 AI Network Status")

if cpu > 80 or latency > 40:
    st.error("⚠️ Congestion Detected")
    st.write("Suggested Path: R1 → R2 → R3")
else:
    st.success("✅ Network Healthy")
    st.write("Current Path: R1 → R2 → R3")

st.divider()

# Graphs
st.subheader("📈 CPU Usage")
st.line_chart(df["cpu_percent"])

st.subheader("📈 Memory Usage")
st.line_chart(df["memory_percent"])

st.subheader("📈 Latency")
st.line_chart(df["latency_ms"])

st.subheader("📈 Bytes Sent")
st.line_chart(df["bytes_sent"])

st.subheader("📈 Bytes Received")
st.line_chart(df["bytes_received"])

st.divider()

st.subheader("📋 Recent Metrics")
st.dataframe(df.tail(10))
