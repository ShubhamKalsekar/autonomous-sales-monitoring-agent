# import streamlit as st
# from streamlit_autorefresh import st_autorefresh
# import pandas as pd
# import json
# import os

# from agent import (
#     load_data,
#     analyze_with_memory
# )

# st.set_page_config(
#  page_title="AI Monitoring Agent",
#  layout="wide"
# )

# # Auto refresh every 120 sec
# st_autorefresh(
#  interval=12000,
#  key="refresh"
# )

# st.title(
#  "Autonomous Sales Monitoring Agent"
# )

# data=load_data()

# result=analyze_with_memory(data)


# st.subheader("Live Sales Data")
# st.dataframe(data)

# c1,c2=st.columns(2)

# with c1:
#     st.metric(
#       "Risk Level",
#       result["risk_level"]
#     )

# with c2:
#     st.metric(
#       "Incident Repeats",
#       result["incident_repeats"]
#     )


# st.subheader("Observation")
# st.write(
#  result["observation"]
# )

# st.subheader("Learning")
# st.write(
#  result["learning"]
# )

# st.subheader(
#  "Recommended Action"
# )
# st.write(
#  result["recommended_action"]
# )


# st.subheader(
#  "Incident History"
# )

# if os.path.exists(
#  "incident_memory.json"
# ):
#     with open(
#      "incident_memory.json",
#      "r"
#     ) as f:

#         memory=json.load(f)

#     if memory:
#         st.dataframe(
#           pd.DataFrame(memory)
#         )

import streamlit as st
from streamlit_autorefresh import st_autorefresh
import pandas as pd
import random
from datetime import datetime
from collections import deque


# ---------------------------
# Simulated Live Sales Feed
# ---------------------------

if "sales_feed" not in st.session_state:
    st.session_state.sales_feed = deque(maxlen=25)


def generate_sales():

    value=random.randint(
        00,
        9000
    )

    st.session_state.sales_feed.append(
      {
       "timestamp":datetime.now().strftime(
         "%H:%M:%S"
       ),
       "sales":value
      }
    )


# refresh every 10 seconds
st_autorefresh(
 interval=10000,
 key="live_refresh"
)

# simulate incoming record
generate_sales()


data=pd.DataFrame(
 list(
   st.session_state.sales_feed
 )
)


# ---------------------------
# Risk Logic
# ---------------------------

def detect_risk(df):

    if len(df)<2:
        return "Low","Bootstrapping"

    latest=df["sales"].iloc[-1]
    prev=df["sales"].iloc[-2]
    avg=df["sales"].mean()

    if prev==0:
        drop=0
    else:
        drop=((prev-latest)/prev)*100


    if latest < avg*0.75 or drop>20:
        return "High","Sales anomaly detected"

    elif drop>10:
        return "Medium","Moderate decline"

    return "Low","Sales stable"


risk,obs=detect_risk(data)


# ---------------------------
# UI
# ---------------------------

st.set_page_config(
 page_title="Autonomous Monitoring Agent",
 layout="wide"
)

st.title(
"Autonomous Sales Monitoring Agent"
)


# Risk badge colors
if risk=="High":
    st.markdown(
      "## 🔴 Risk Level: HIGH"
    )

elif risk=="Low":
    st.markdown(
      "## 🟢 Risk Level: LOW"
    )

else:
    st.markdown(
      "## Risk Level: MEDIUM"
    )


st.write(
 f"Observation: {obs}"
)


# ---------------------------
# Scrollable table (fixed size)
# ---------------------------

st.subheader(
"Live Sales Stream"
)

html_table=data.to_html(
 index=False
)

st.markdown(
 f'''
<div style="
height:220px;
overflow-y:auto;
border:1px solid #ccc;
padding:10px;
border-radius:10px;">
{html_table}
</div>
''',
unsafe_allow_html=True
)


# last 5 rows highlighted separately
st.subheader(
"Latest 5 Events"
)

st.dataframe(
 data.tail(5),
 use_container_width=True,
 height=215
)

# simple live metric
st.metric(
"Current Sales",
int(
 data.iloc[-1]["sales"]
)
)

st.metric(
"Average Sales",
round(
 data["sales"].mean(),2
)
)