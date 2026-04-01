# ============================================
# 🎓 EduPro Course Demand & Revenue Predictor
# Advanced Visualization Version
# ============================================

import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# ------------------------------
# App Config
# ------------------------------
st.set_page_config(page_title="EduPro Predictor", layout="wide")

# ------------------------------
# Title
# ------------------------------
st.title("🎓 EduPro Course Demand & Revenue Predictor")

st.markdown("""
Predict course enrollment and revenue using course features.
Includes interactive visual insights.
""")

# ------------------------------
# Sidebar Inputs
# ------------------------------
st.sidebar.header("📥 Course Inputs")

price = st.sidebar.slider("Course Price ($)", 10, 500, 100)
duration = st.sidebar.slider("Course Duration (hours)", 1, 50, 10)
rating = st.sidebar.slider("Course Rating", 1.0, 5.0, 4.0)
experience = st.sidebar.slider("Instructor Experience (years)", 0, 20, 5)

# ------------------------------
# Simple Model
# ------------------------------
def simple_model(price, duration, rating, experience):
    score = (
        (rating * 20) +
        (experience * 2) +
        (duration * 1.5) -
        (price * 0.3)
    )
    return max(int(score), 0)

# ------------------------------
# Prediction
# ------------------------------
if st.button("🔍 Predict"):

    prediction = simple_model(price, duration, rating, experience)
    revenue = prediction * price

    st.subheader("📊 Results")

    col1, col2 = st.columns(2)

    col1.metric("📈 Enrollment", prediction)
    col2.metric("💰 Revenue", f"${revenue}")

    # ------------------------------
    # Visualization Section
    # ------------------------------
    st.subheader("📊 Visualizations")

    col1, col2 = st.columns(2)

    # 📊 Bar Chart
    with col1:
        fig1, ax1 = plt.subplots()
        ax1.bar(["Enrollment"], [prediction])
        ax1.set_title("Predicted Enrollment")
        st.pyplot(fig1)

    # 📈 Price vs Enrollment Curve
    with col2:
        prices = np.linspace(10, 500, 50)
        enrollments = [simple_model(p, duration, rating, experience) for p in prices]

        fig2, ax2 = plt.subplots()
        ax2.plot(prices, enrollments)
        ax2.set_title("Price vs Enrollment")
        ax2.set_xlabel("Price")
        ax2.set_ylabel("Enrollment")
        st.pyplot(fig2)

    # ------------------------------
    # More Visualizations
    # ------------------------------
    st.subheader("📊 Advanced Insights")

    col3, col4 = st.columns(2)

    # ⭐ Rating Impact
    with col3:
        ratings = np.linspace(1, 5, 50)
        enrollments_rating = [simple_model(price, duration, r, experience) for r in ratings]

        fig3, ax3 = plt.subplots()
        ax3.plot(ratings, enrollments_rating)
        ax3.set_title("Rating vs Enrollment")
        ax3.set_xlabel("Rating")
        st.pyplot(fig3)

    # 👨‍🏫 Experience Impact
    with col4:
        exp = np.arange(0, 20)
        enrollments_exp = [simple_model(price, duration, rating, e) for e in exp]

        fig4, ax4 = plt.subplots()
        ax4.plot(exp, enrollments_exp)
        ax4.set_title("Experience vs Enrollment")
        ax4.set_xlabel("Experience (years)")
        st.pyplot(fig4)
# ------------------------------
# Insights Section (Advanced)
# ------------------------------
st.subheader("💡 Insights")

insights = []

# 📉 Price Impact
if price > 200:
    insights.append("⚠️ High course price may reduce enrollment significantly.")
elif price < 50:
    insights.append("💸 Low pricing can attract more students but may reduce revenue per user.")
else:
    insights.append("✅ Medium pricing is optimal for balancing demand and revenue.")

# ⭐ Rating Impact
if rating >= 4.5:
    insights.append("⭐ Excellent course rating strongly boosts enrollment.")
elif rating < 3:
    insights.append("⚠️ Low rating may negatively impact course demand.")
else:
    insights.append("👍 Moderate rating provides stable enrollment.")

# 👨‍🏫 Experience Impact
if experience > 10:
    insights.append("👨‍🏫 Highly experienced instructor increases credibility and demand.")
elif experience < 3:
    insights.append("📉 Low instructor experience may reduce student trust.")
else:
    insights.append("📊 Moderate experience provides consistent performance.")

# ⏱️ Duration Impact
if duration > 20:
    insights.append("⏱️ Longer courses may lead to lower completion rates.")
elif duration < 5:
    insights.append("⚡ Short courses are attractive but may offer limited depth.")
else:
    insights.append("📘 Medium duration courses are most preferred by learners.")

# 📊 Combined Insight
if rating > 4.5 and price < 150:
    insights.append("🔥 High rating + affordable price = BEST demand combination.")

if experience > 10 and rating > 4:
    insights.append("🏆 Expert instructor with high rating creates premium course value.")

# ------------------------------
# Display Insights
# ------------------------------
for insight in insights:
    st.write(insight)
    
# ------------------------------
# Footer
# ------------------------------
st.markdown("---")
st.markdown("🚀 EduPro Predictive Analytics Dashboard")