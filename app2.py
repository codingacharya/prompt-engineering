import streamlit as st
import pandas as pd
import json

# -------------------------
# Page Configuration
# -------------------------

st.set_page_config(
    page_title="Prompt Engineering Demo",
    layout="wide"
)

st.title("🤖 Prompt Engineering & Context Injection (Without API)")

st.write(
    "This project demonstrates Prompt Engineering, "
    "Context Injection, and JSON Output Enforcement "
    "without using any AI API."
)

# -------------------------
# Load Dataset
# -------------------------

df = pd.read_csv("employees.csv")

st.subheader("Employee Dataset")

st.dataframe(df)

# -------------------------
# User Question
# -------------------------

question = st.text_input(
    "Ask a Question",
    placeholder="Who has highest salary?"
)

# -------------------------
# Simulated AI Function
# -------------------------

def simulated_ai(question, dataframe):

    q = question.lower()

    if "highest salary" in q:

        emp = dataframe.loc[dataframe["salary"].idxmax()]

        return {
            "question": question,
            "answer": emp["name"],
            "reason": f"{emp['name']} has the highest salary of {emp['salary']}"
        }

    elif "lowest salary" in q:

        emp = dataframe.loc[dataframe["salary"].idxmin()]

        return {
            "question": question,
            "answer": emp["name"],
            "reason": f"{emp['name']} has the lowest salary of {emp['salary']}"
        }

    elif "hr" in q:

        count = len(
            dataframe[dataframe["department"] == "HR"]
        )

        return {
            "question": question,
            "answer": str(count),
            "reason": f"{count} employees belong to HR department"
        }

    elif "data science" in q:

        employees = dataframe[
            dataframe["department"] == "Data Science"
        ]["name"].tolist()

        return {
            "question": question,
            "answer": employees,
            "reason": "Employees working in Data Science"
        }

    elif "most experienced" in q:

        emp = dataframe.loc[
            dataframe["experience"].idxmax()
        ]

        return {
            "question": question,
            "answer": emp["name"],
            "reason": f"{emp['name']} has {emp['experience']} years experience"
        }

    else:

        return {
            "question": question,
            "answer": "Not Found",
            "reason": "Question pattern not supported"
        }

# -------------------------
# Generate Prompt
# -------------------------

if st.button("Generate Response"):

    dataset_context = df.to_dict(
        orient="records"
    )

    prompt = f"""
SYSTEM ROLE:
You are an HR Analytics Assistant.

CONTEXT:
{dataset_context}

QUESTION:
{question}

OUTPUT FORMAT:
{{
    "question":"",
    "answer":"",
    "reason":""
}}
"""

    st.subheader("Generated Prompt")

    st.code(prompt)

    response = simulated_ai(
        question,
        df
    )

    st.subheader("JSON Output")

    st.json(response)

    st.subheader("Raw JSON")

    st.code(
        json.dumps(
            response,
            indent=4
        ),
        language="json"
    )