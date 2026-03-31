import streamlit as st
import pandas as pd
import random
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Flight Delay Predictor", page_icon="✈️", layout="centered")

st.title("✈️ AI Flight Delay Prediction System")

st.markdown("### Enter Flight Details")

airport = st.selectbox(
    "Select Airport",
    ["Delhi Airport","Mumbai Airport","Chennai Airport","Bangalore Airport","Hyderabad Airport"]
)

airline = st.selectbox(
    "Select Airline",
    ["IndiGo","Air India","SpiceJet","Vistara","Akasa Air"]
)

weather = st.selectbox(
    "Weather Condition",
    ["Clear","Rain","Fog","Storm"]
)

distance = st.number_input("Flight Distance (km)",100,3000)

day = st.slider("Day of Week (1=Mon,7=Sun)",1,7)

departure = st.slider("Departure Time (24hr)",0,23)

if st.button("Predict Flight Delay"):

    delay_probability = random.randint(20,60)

    if weather in ["Storm","Fog"]:
        delay_probability += 20

    if departure > 18:
        delay_probability += 10

    if distance > 1500:
        delay_probability += 10

    if delay_probability > 60:
        result = "⚠️ Flight Likely Delayed"
    else:
        result = "✅ Flight On Time"

    st.subheader("Prediction Result")

    st.write("Airport:",airport)
    st.write("Airline:",airline)
    st.write("Weather:",weather)

    st.success(result)

    st.write("Delay Probability:",delay_probability,"%")

    st.progress(delay_probability)

    chart_data = pd.DataFrame({
        'Status':['Delay Probability','On Time Probability'],
        'Value':[delay_probability,100-delay_probability]
    })

    fig, ax = plt.subplots()
    ax.bar(chart_data['Status'], chart_data['Value'])
    st.pyplot(fig)

st.markdown("---")
st.caption("AI Flight Delay Prediction Project | Developed using Streamlit")