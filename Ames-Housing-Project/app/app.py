import streamlit as st
import numpy as np

st.title("🏠 House Price Prediction")

# Inputs
area = st.number_input("Enter Area (sq ft)", min_value=500, max_value=5000, value=1000)
bedrooms = st.number_input("Number of Bedrooms", min_value=1, max_value=5, value=2)
bathrooms = st.number_input("Number of Bathrooms", min_value=1, max_value=4, value=1)

# Dummy prediction logic (replace later with ML model)
def predict_price(area, bedrooms, bathrooms):
    return area * 3000 + bedrooms * 50000 + bathrooms * 30000

# Button
if st.button("Predict Price"):
    price = predict_price(area, bedrooms, bathrooms)
    st.success(f"Estimated Price: ₹ {price:,.2f}")