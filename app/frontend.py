import streamlit as st
import requests

st.set_page_config(page_title="Churn Predictor", page_icon="📞")
st.title("📞 Customer Churn Predictor")
st.write("Fill in the customer details to predict if they will churn.")

st.subheader("Customer Details")

col1, col2 = st.columns(2)

with col1:
    senior = st.selectbox("Senior Citizen", [0, 1])
    tenure = st.slider("Tenure (months)", 0, 72, 12)

with col2:
    monthly = st.number_input("Monthly Charges ($)", 0.0, 200.0, 65.5)
    total = st.number_input("Total Charges ($)", 0.0, 10000.0, 786.0)

if st.button(" Predict Churn"):
    payload = {
        "SeniorCitizen": senior,
        "tenure": tenure,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }
    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        result = response.json()

        if result["churn"]:
            st.error(f" This customer is LIKELY TO CHURN!")
        else:
            st.success(f" This customer is LIKELY TO STAY!")

        st.metric("Churn Probability", f"{result['churn_probability'] * 100:.1f}%")

    except:
        st.error(" Cannot connect to API. Make sure FastAPI is running!")