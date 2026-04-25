import streamlit as st
from streamlit_autorefresh import st_autorefresh
import pandas as pd
import json
import os

from agent import (
    load_data,
    analyze_with_memory
)

st.set_page_config(
 page_title="AI Monitoring Agent",
 layout="wide"
)

# Auto refresh every 120 sec
st_autorefresh(
 interval=12000,
 key="refresh"
)

st.title(
 "Autonomous Sales Monitoring Agent"
)

data=load_data()

result=analyze_with_memory(data)


st.subheader("Live Sales Data")
st.dataframe(data)

c1,c2=st.columns(2)

with c1:
    st.metric(
      "Risk Level",
      result["risk_level"]
    )

with c2:
    st.metric(
      "Incident Repeats",
      result["incident_repeats"]
    )


st.subheader("Observation")
st.write(
 result["observation"]
)

st.subheader("Learning")
st.write(
 result["learning"]
)

st.subheader(
 "Recommended Action"
)
st.write(
 result["recommended_action"]
)


st.subheader(
 "Incident History"
)

if os.path.exists(
 "incident_memory.json"
):
    with open(
     "incident_memory.json",
     "r"
    ) as f:

        memory=json.load(f)

    if memory:
        st.dataframe(
          pd.DataFrame(memory)
        )