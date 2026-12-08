from retention_engine import generate_retention_recommendations

customer_data = {
    "last_login_days": 45,
    "watch_hours": 5.0,
    "avg_watch_time_per_day": 0.2,
    "subscription_type": "Basic"
}

prediction = {
    "risk_level": "High"
}

recommendations = generate_retention_recommendations(
    customer_data,
    prediction
)

for i, recommendation in enumerate(recommendations, 1):
    print(f"{i}. {recommendation}")