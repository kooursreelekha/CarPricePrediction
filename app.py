import pickle
import pandas as pd
import streamlit as st
with open("car_list.pkl", "rb") as file:
    data = pickle.load(file)

with open("LinearRegressionModel.pkl","rb") as f:
    pipe=pickle.load(f)

car_names = sorted(data["name"].dropna().unique())
companies = sorted(data["company"].dropna().unique())
years = sorted(data["year"].dropna().unique(), reverse=True)

st.header('Car Price Prediction')

selected_car = st.selectbox("Select a car:", car_names)

selected_model = st.selectbox("Select a model:", companies)

selected_year = st.selectbox("Select a year of purchase:", years)

fuel_options = ["Petrol", "Diesel"]
selected_fuel= st.selectbox("Select a fuel type:", fuel_options)


kms = st.text_input("Enter the no.of Kilometers car travelled:")

if st.button("Predict Price"):

    input_df = pd.DataFrame([{
        "company": selected_model,
        "name": selected_car,
        "year": selected_year,
        "fuel_type": selected_fuel,
        "kms_driven": kms
    }])

    try:
        prediction = pipe.predict(input_df)[0]
        st.success(f" Estimated Price: ₹ {round(prediction, 2)}")
    except Exception as e:
        st.error(f"Prediction failed: {e}")

