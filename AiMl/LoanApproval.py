import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# 💾 Step 1: Create Sample Dataset
data = pd.DataFrame({
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Female', 'Male', 'Female', 'Male', 'Male', 'Female'],
    'Married': ['Yes', 'No', 'Yes', 'No', 'Yes', 'Yes', 'No', 'No', 'Yes', 'Yes'],
    'Education': ['Graduate', 'Not Graduate', 'Graduate', 'Graduate', 'Not Graduate', 'Graduate', 'Graduate', 'Not Graduate', 'Graduate', 'Graduate'],
    'ApplicantIncome': [9.2, 3.6, 6.5, 1.5, 8.8, 2.2, 4.5, 6.0, 10.0, 5.7],   # ₹0.1L–₹10.0L
    'LoanAmount':      [8.0, 4.0, 4.5, 2.0, 25.0, 2.5, 5.0, 12.0, 30.0, 6.0],  # ₹1L–₹50L
    'Credit_History':  [1,   0,   1,   1,   1,   0,   1,   0,   1,   1],
    'Loan_Status':     ['Y', 'N', 'Y', 'Y', 'N', 'N', 'Y', 'N', 'Y', 'Y']
})

# 🔄 Step 2: Encode Categorical Columns
encoders = {}
for col in ['Gender', 'Married', 'Education', 'Loan_Status']:
    le = LabelEncoder()
    data[col] = le.fit_transform(data[col])
    encoders[col] = le  # Save encoder for inference

# 🧪 Step 3: Train Model
X = data.drop('Loan_Status', axis=1)
y = data['Loan_Status']
model = RandomForestClassifier()
model.fit(X, y)

# 🖥️ Step 4: Streamlit UI
st.header("Loan Approval Predictor 💰")

gender = st.selectbox("Gender", ['Male', 'Female'])
married = st.selectbox("Married", ['Yes', 'No'])
education = st.selectbox("Education", ['Graduate', 'Not Graduate'])
income = st.slider("Applicant Income(in Lakhs)", min_value=0.1, max_value=10.0, step=0.1)
loan_amt = st.slider("Loan Amount (in Lakhs)", min_value=1, max_value=50, step=1)
credit = st.selectbox("Credit History", [1, 0])

# 🧮 Step 5: Encode Input
input_data = pd.DataFrame({
    'Gender': [gender],
    'Married': [married],
    'Education': [education],
    'ApplicantIncome': [income],
    'LoanAmount': [loan_amt],
    'Credit_History': [credit]
})

# Use saved encoders to transform input
for col in ['Gender', 'Married', 'Education']:
    input_data[col] = encoders[col].transform(input_data[col])

# 🧠 Step 6: Predict & Display
if st.button("Predict Loan Status"):
    prediction = model.predict(input_data)[0]
    result = "✅ Approved" if prediction == 1 else "❌ Rejected"
    st.subheader(f"Loan Prediction Result: {result}")