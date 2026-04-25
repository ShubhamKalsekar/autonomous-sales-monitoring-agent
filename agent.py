# from openai import OpenAI
# import pandas as pd

# client = OpenAI(api_key="6169d65ba19bc0e457476be1fb9f7220")  # replace this

# def load_data():
#     return pd.read_csv("sales_data.csv")

# def analyze_with_llm(data):
#     # Convert last few rows to text
#     recent_data = data.tail(5).to_string(index=False)

#     prompt = f"""
#     You are a business analyst AI.

#     Here is recent sales data:
#     {recent_data}

#     Tasks:
#     1. Analyze the trend
#     2. Detect any issue
#     3. Suggest action

#     Keep answer short and clear.
#     """

#     response = client.chat.completions.create(
#         model="gpt-4.1-mini",
#         messages=[
#             {"role": "user", "content": prompt}
#         ]
#     )

#     return response.choices[0].message.content


# ************* Poor Logic Build by below code  ***************


# import pandas as pd
# import ollama

# def load_data():
#     return pd.read_csv("sales_data.csv")

# def analyze_with_llm(data):
#     recent_data = data.tail(5).to_string(index=False)

#     prompt = f"""
#     You are a business analyst AI.

#     Here is recent sales data:
#     {recent_data}

#     Tasks:
#     1. Analyze the trend
#     2. Detect any issue
#     3. Suggest action

#     Keep answer short and clear.
#     """

#     response = ollama.chat(
#         model='phi',
#         messages=[
#             {"role": "user", "content": prompt}
#         ]
#     )

#     return response['message']['content']


import pandas as pd
import json
import os
from datetime import datetime


# --------------------------
# Load Sales Data
# --------------------------

def load_data():
    data = pd.read_csv("sales_data.csv")
    data = data.dropna()
    return data

# --------------------------
# Memory File Setup
# --------------------------

MEMORY_FILE="incident_memory.json"


def initialize_memory():

    if not os.path.exists(MEMORY_FILE):

        with open(MEMORY_FILE,"w") as f:
            json.dump([],f)



def load_memory():

    initialize_memory()

    with open(MEMORY_FILE,"r") as f:
        return json.load(f)



def save_memory(memory):

    with open(MEMORY_FILE,"w") as f:
        json.dump(memory,f,indent=4)


# --------------------------
# Risk Detection
# --------------------------
def detect_risk(data):

    sales=data["sales"]

    latest=sales.iloc[-1]
    previous=sales.iloc[-2]


    # Prevent divide by zero
    if previous == 0:
        drop = 0
    else:
        drop=((previous-latest)/previous)*100


    avg=sales.mean()

    threshold=avg*0.75

    reasons=[]

    risk="Low"


    if latest < threshold:
        reasons.append(
            "Sales below historical average"
        )
        risk="High"


    if drop > 20:
        reasons.append(
            "Sudden sales drop detected"
        )
        risk="High"


    elif drop >10 and risk!="High":
        reasons.append(
            "Moderate decline detected"
        )
        risk="Medium"


    if not reasons:
        reasons.append(
            "Sales stable"
        )


    return {
        "risk":risk,
        "reason":"; ".join(reasons)
    }


# --------------------------
# Memory Learning Layer
# --------------------------
from datetime import datetime

def check_incident_history(reason):

    memory=load_memory()

    today=str(
      datetime.now().date()
    )

    similar_count=0

    for incident in memory:

        if (
          incident["reason"]==reason
          and incident["timestamp"].startswith(today)
        ):
            similar_count +=1

    return similar_count

# --------------------------
# Agent Analysis
# --------------------------
def analyze_with_memory(data):

    risk_info=detect_risk(data)

    repeats=check_incident_history(
        risk_info["reason"]
    )


    # Adaptive recommendations
    if repeats >=5:

        action=(
          "Critical recurring issue. "
          "Immediate escalation required."
        )

        learning=(
          "Agent learned this is persistent."
        )


    elif repeats >=3:

        action=(
          "Escalate to management and audit root cause."
        )

        learning=(
         "Recurring anomaly detected. "
         "Increasing response severity."
        )


    else:

        action=(
         "Monitor and investigate anomaly."
        )

        learning=(
         "No recurring pattern detected."
        )



    result={

        "observation":
            risk_info["reason"],

        "risk_level":
            risk_info["risk"],

        "incident_repeats":
            repeats,

        "learning":
            learning,

        "recommended_action":
            action
    }


    return result


# --------------------------
# Store Incident (Learning)
# --------------------------

def take_action(result):

    memory=load_memory()

    current_signature=(
       result["risk_level"]
       + "|"
       + result["observation"]
    )


    # Check if same incident already active
    if len(memory)>0:

        last_signature=(
          memory[-1]["risk"]
          + "|"
          + memory[-1]["reason"]
        )

        if current_signature==last_signature:

            print(
             "Duplicate incident skipped."
            )

            return


    # Only save if new incident
    incident={
        "timestamp":str(
           datetime.now()
        ),
        "reason":
            result["observation"],
        "risk":
            result["risk_level"]
    }

    memory.append(
      incident
    )

    save_memory(
      memory
    )


    with open(
      "agent_log.txt",
      "a"
    ) as f:

        f.write(
         str(result)+"\n"
        )


    if result["risk_level"]=="High":
        print(
         "ALERT: Critical issue"
        )

    elif result["risk_level"]=="Medium":
        print(
         "Warning detected"
        )

    else:
        print(
         "Normal operations"
        )