import numpy as np 
import joblib
import streamlit as st # web app बनाने के लिए।

model = joblib.load("model.pkl") #पहले से trained machine learning model (model.pkl) को load करने के लिए।
st.title("House Price Prediction")  #

st.markdown("---") #horizontal line (divider)।

st.write("This app uses machine learning for predicting house price with given features of the house. For using this app you can enter the inpufrom this and the use prdict button:")

st.markdown("---")

# Users input le rha hai form se
bedrooms = st.number_input("Enter number of bedrooms", min_value = 0, value=0)
bathrooms = st.number_input("Number of bathrooms", min_value = 0, value=0)
livingarea = st.number_input("Enter living area in square feet", min_value = 0, value=0)
condition = st.number_input("condition", min_value = 0, value = 0)
numbeerofschools = st.number_input("Enter number of schools nearby", min_value = 0, value=0)
st.markdown("---")


# Features ko model me dena hai prediction ke liye (means array me dalana hai prediction ke liye)
X = [[bedrooms, bathrooms, livingarea, condition, numbeerofschools]]
predictbutton = st.button("Predict!") # predict button bnana hai

if predictbutton:
    
    st.balloons()
    X_array = np.array(X)
    prediction = model.predict(X_array)[0]
    st.write(f"The predicted price of the house is ${prediction:,.2f}") 
else:
    st.write("please use predict button after entering values")

# oreder of X number of bedrooms', 'number of bathrooms', 'living area',
     #  'condition of the house', 'Number of schools nearby#

