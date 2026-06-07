import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open("severity_model.pkl", "rb"))

st.title("Smart Emergency Dispatch System")

st.write("Enter emergency details")

call_type = st.number_input("Call Type", min_value=0)
battalion = st.number_input("Battalion", min_value=0)
station_area = st.number_input("Station Area", min_value=0)
unit_type = st.number_input("Unit Type", min_value=0)
num_alarms = st.number_input("Number of Alarms", min_value=1)

fire_district = st.number_input("Fire Prevention District", min_value=0)
supervisor_district = st.number_input("Supervisor District", min_value=0)
neighborhood = st.number_input("Neighborhood", min_value=0)
delay_category = st.number_input("Delay Category", min_value=0)

if st.button("Predict Severity"):

    sample = pd.DataFrame(
        [[
            call_type,
            battalion,
            station_area,
            unit_type,
            num_alarms,
            fire_district,
            supervisor_district,
            neighborhood,
            delay_category
        ]],
        columns=[
            "CallType",
            "Battalion",
            "StationArea",
            "UnitType",
            "NumAlarms",
            "FirePreventionDistrict",
            "SupervisorDistrict",
            "Neighborhood",
            "DelayCategory"
        ]
    )

    prediction = model.predict(sample)

    if prediction[0] == 1:

        st.success("Predicted Severity : Medium")

        st.write("Recommended Units : Fire Engine + Ambulance")
        st.write("Priority : High")
        st.write("Response : Immediate Dispatch")

    else:

        st.success("Predicted Severity : Low")

        st.write("Recommended Units : Single Fire Unit")
        st.write("Priority : Low")
        st.write("Response : Monitor Situation")