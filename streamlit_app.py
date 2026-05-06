import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("crypto_volatility_model.pkl")

st.title("📈 Cryptocurrency Volatility Predictor")

st.write("Enter cryptocurrency market data:")

# Inputs
open_price = st.number_input("Open Price")
high_price = st.number_input("High Price")
low_price = st.number_input("Low Price")
close_price = st.number_input("Close Price")
volume = st.number_input("Volume")
marketcap = st.number_input("Market Cap")
ma7 = st.number_input("7-Day Moving Average")
rolling_vol = st.number_input("Rolling Volatility")
volume_marketcap_ratio = st.number_input("Volume/Market Cap Ratio")
daily_return = st.number_input("Daily Return")

# Prediction button
if st.button("Predict Volatility"):

    features = np.array([[
        open_price,
        high_price,
        low_price,
        close_price,
        volume,
        marketcap,
        ma7,
        rolling_vol,
        volume_marketcap_ratio,
        daily_return
    ]])

    prediction = model.predict(features)

    st.success(f"Predicted Volatility: {prediction[0]:.6f}")