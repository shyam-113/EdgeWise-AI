import streamlit as st
import requests
import pandas as pd

from app.assistant import maintenance_assistant
from app.database import get_history

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="EdgeWise AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 EdgeWise AI")
st.subheader("Industrial Predictive Maintenance Dashboard")

st.markdown("---")

# -----------------------------
# Machine Input
# -----------------------------
st.header("Enter Machine Details")

col1, col2 = st.columns(2)

with col1:

    machine = st.selectbox(
        "Machine Type",
        ["Low (L)", "Medium (M)", "High (H)"]
    )

    machine_mapping = {
        "Low (L)": 0,
        "Medium (M)": 1,
        "High (H)": 2
    }

    machine_type = machine_mapping[machine]

    air_temp = st.number_input(
        "Air Temperature (K)",
        value=300.0
    )

    process_temp = st.number_input(
        "Process Temperature (K)",
        value=310.0
    )

with col2:

    speed = st.number_input(
        "Rotational Speed (RPM)",
        value=1500
    )

    torque = st.number_input(
        "Torque (Nm)",
        value=40.0
    )

    tool_wear = st.number_input(
        "Tool Wear (min)",
        value=20
    )

# -----------------------------
# Prediction
# -----------------------------
if st.button("🚀 Predict Machine Health"):

    payload = {
        "Type": machine_type,
        "air_temperature": air_temp,
        "process_temperature": process_temp,
        "rotational_speed": speed,
        "torque": torque,
        "tool_wear": tool_wear
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=payload
    )

    if response.status_code == 200:

        result = response.json()

        st.success("Prediction Completed Successfully")

        st.markdown("---")

        # -----------------------------
        # Machine Information
        # -----------------------------

        st.subheader("Machine Information")

        c1, c2 = st.columns(2)

        with c1:
            st.metric("Machine Type", machine)

        with c2:
            st.metric(
                "Prediction Time",
                pd.Timestamp.now().strftime("%H:%M:%S")
            )

        st.markdown("---")

        # -----------------------------
        # Main Metrics
        # -----------------------------

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("Status", result["Status"])

        with c2:
            st.metric(
                "Failure Chance",
                result["Failure Chance"]
            )

        with c3:
            st.metric(
                "Remaining Useful Life",
                result["Remaining Useful Life"]
            )

        st.markdown("---")

        # -----------------------------
        # Health Score
        # -----------------------------

        st.subheader("Machine Health")

        health = float(
            result["Health Score"].replace("%", "")
        )

        st.progress(int(health))

        st.metric(
            "Health Score",
            result["Health Score"]
        )

        # -----------------------------
        # Risk Level
        # -----------------------------

        risk = result["Risk Level"]

        if risk == "Low":

            st.success("🟢 LOW RISK")

        elif risk == "Medium":

            st.warning("🟡 MEDIUM RISK")

        else:

            st.error("🔴 HIGH RISK")

        # -----------------------------
        # Recommendation
        # -----------------------------

        st.subheader("Maintenance Recommendation")

        st.info(result["Recommendation"])

        # -----------------------------
        # Explainable AI
        # -----------------------------

        st.subheader("Why did the AI predict this?")

        for reason in result["Explanation"]:

            st.write("✔", reason)

        # -----------------------------
        # AI Assistant
        # -----------------------------

        st.markdown("---")

        st.header("🤖 AI Maintenance Assistant")

        assistant_response = maintenance_assistant(result)

        st.success(assistant_response)

    else:

        st.error("Unable to connect to FastAPI.")

# -----------------------------
# Prediction History
# -----------------------------

st.markdown("---")

st.header("Prediction History")

history = get_history()

if history:

    history_df = pd.DataFrame(
        history,
        columns=[
            "Machine Type",
            "Health Score",
            "Failure Chance",
            "Risk Level",
            "RUL",
            "Status",
            "Timestamp"
        ]
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

else:

    st.info("No prediction history available.")