import streamlit as st
import pandas as pd
import pickle
import numpy as np

# title
st.title("Customer Churn Prediction App")

# load model
model = pickle.load(open("model.pkl", "rb"))

# user inputs
age = st.number_input("Age")
gender = st.number_input("Gender (0=Male, 1=Female)")
tenure = st.number_input("Tenure")
usage = st.number_input("Usage Frequency")
support_calls = st.number_input("Support Calls")
payment_delay = st.number_input("Payment Delay")
subscription = st.number_input("Subscription Type (0/1/2)")
contract_length = st.number_input("Contract Length")
total_spend = st.number_input("Total Spend")
last_interaction = st.number_input("Days Since Last Interaction")

# prediction button
if st.button("Predict"):
    input_data = np.array([[age, gender, tenure, usage, support_calls,
                            payment_delay, subscription, contract_length,
                            total_spend, last_interaction]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("Customer will Churn ")
    else:
        st.success("Customer will Stay ")