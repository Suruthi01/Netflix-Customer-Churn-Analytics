import streamlit as st
import requests
from retention_engine import generate_retention_recommendations

API_URL = "https://netflix-customer-churn-analytics-azl6.onrender.com/predict"

# Page configuration
st.set_page_config(
    page_title="Netflix Customer Retention Assistant",
    page_icon="🎬",
    layout="wide"
)

# Application title
st.title("🎬 Netflix AI-Powered Customer Retention Assistant")

st.write(
    "Predict customer churn and generate intelligent "
    "customer retention recommendations."
)

st.divider()

# Main sections
st.header("Customer Churn Prediction")

st.write("Enter customer details to predict churn risk.")

customer_id = st.number_input(
    "Customer ID",
    min_value=1,
    value=1001
)

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=28
)

subscription = st.selectbox(
    "Subscription Type",
    ["Basic", "Standard", "Premium"]
)

watch_hours = st.number_input(
    "Watch Hours",
    min_value=0.0,
    value=5.0
)

last_login = st.number_input(
    "Days Since Last Login",
    min_value=0,
    value=45
)


gender = st.selectbox("Gender", ["Male", "Female"])

region = st.selectbox(
    "Region", ["North", "South", "East", "West"]
)

device = st.selectbox(
    "Device", ["Mobile", "TV", "Laptop", "Tablet"]
)

monthly_fee = st.number_input(
    "Monthly Fee", min_value=0.0, value=199.0
)

payment_method = st.selectbox(
    "Payment Method", ["UPI", "Credit Card", "Debit Card", "Net Banking"]
)

number_of_profiles = st.number_input(
    "Number of Profiles", min_value=1, value=1
)

avg_watch_time_per_day = st.number_input(
    "Average Watch Time Per Day", min_value=0.0, value=0.2
)

favorite_genre = st.selectbox(
    "Favorite Genre", ["Drama", "Comedy", "Action", "Thriller"]
)

flag_watchtime_gt24 = st.selectbox(
    "Watch Time Greater Than 24 Hours?", ["0", "1"]
)

is_bad_watchtime = st.selectbox(
    "Bad Watch Time Flag", [0, 1]
)



if st.button("Predict Churn"):

    customer_data = {
        "customer_id": int(customer_id),
        "age": int(age),
        "gender": gender,
        "subscription_type": subscription,
        "watch_hours": float(watch_hours),
        "last_login_days": int(last_login),
        "region": region,
        "device": device,
        "monthly_fee": float(monthly_fee),
        "payment_method": payment_method,
        "number_of_profiles": int(number_of_profiles),
        "avg_watch_time_per_day": float(avg_watch_time_per_day),
        "favorite_genre": favorite_genre,
        "flag_watchtime_gt24": str(flag_watchtime_gt24),
        "is_bad_watchtime": int(is_bad_watchtime)
    }

    try:
        with st.spinner("Predicting customer churn..."):

            response = requests.post(
                API_URL,
                json=customer_data,
                timeout=120
            )

            if response.status_code != 200:
                st.error(f"API Status Code: {response.status_code}")
                st.code(response.text)
                st.stop()

            result = response.json()

        # Display prediction
        st.subheader("Churn Prediction Result")

        st.metric(
            "Churn Probability",
            f"{result['churn_probability'] * 100:.2f}%"
        )

        st.write("Prediction:", result["churn_prediction"])
        st.write("Risk Level:", result["risk_level"])

        # Generate retention recommendations
        st.divider()

        st.subheader("Customer Retention Recommendations")

        recommendations = generate_retention_recommendations(
            customer_data,
            result
        )

        for i, recommendation in enumerate(recommendations, 1):
            st.write(f"{i}. {recommendation}")

    except requests.exceptions.RequestException as e:
        st.error(f"API request failed: {e}")