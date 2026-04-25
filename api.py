# from fastapi import FastAPI
# from agent import load_data, analyze_with_llm

# app = FastAPI()

# @app.get("/")
# def home():
#     return {"message": "Agent API is running"}

# @app.get("/analyze")
# def analyze():
#     data = load_data()
#     result = analyze_with_llm(data)
    
#     return {
#         "status": "success",
#         "analysis": result
#     }
from fastapi import FastAPI
from agent import (
load_data,
analyze_with_memory,
take_action
)

app=FastAPI()


@app.get("/")
def home():
    return {
      "message":"Stateful Agent Running"
    }


@app.get("/analyze")
def analyze():

    data=load_data()

    result=analyze_with_memory(data)

    take_action(result)

    return {
        "status":"success",
        "analysis":result
    }