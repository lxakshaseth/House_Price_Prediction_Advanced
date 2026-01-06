import streamlit as st
import pickle
import pandas as pd

with open("model/best_model.pkl","rb") as f:
    model = pickle.load(f)

st.title("🏠 House Price Prediction")

area = st.slider("Area (sq ft)",500,10000,2000)
bedrooms = st.selectbox("Bedrooms",[1,2,3,4,5])
bathrooms = st.selectbox("Bathrooms",[1,2,3,4])
stories = st.selectbox("Stories",[1,2,3])
parking = st.selectbox("Parking",[0,1,2,3])
location = st.selectbox("Location",["Urban","Semi-Urban","Rural"])
furnishing = st.selectbox("Furnishing",["Furnished","Semi-Furnished","Unfurnished"])

if st.button("Predict"):
    df = pd.DataFrame([{
        "area":area,"bedrooms":bedrooms,"bathrooms":bathrooms,
        "stories":stories,"parking":parking,
        "location":location,"furnishing":furnishing
    }])
    price = model.predict(df)[0]
    st.success(f"Estimated Price: ₹ {int(price):,}")
