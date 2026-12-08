def generate_retention_recommendations(customer_data, prediction):

    recommendations = []

    # Check customer login activity
    if customer_data["last_login_days"] >= 30:
        recommendations.append(
            "Send a personalised re-engagement email "
            "to encourage the customer to return."
        )

    # Check viewing activity
    if customer_data["watch_hours"] < 10:
        recommendations.append(
            "Recommend popular content based on the "
            "customer's favourite genre."
        )

    # Check daily watch time
    if customer_data["avg_watch_time_per_day"] < 1:
        recommendations.append(
            "Suggest relevant shows and movies to "
            "improve customer engagement."
        )

    # Check subscription type
    if customer_data["subscription_type"] == "Basic":
        recommendations.append(
            "Review whether the current subscription "
            "plan meets the customer's needs."
        )

    # Check predicted churn risk
    if prediction["risk_level"] == "High":
        recommendations.append(
            "Prioritise this customer for retention "
            "outreach and monitor future engagement."
        )

    if not recommendations:
        recommendations.append(
            "Continue monitoring customer engagement "
            "and provide personalised content suggestions."
        )

    return recommendations