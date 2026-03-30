import streamlit as st
import pickle
import warnings
warnings.filterwarnings("ignore")
import base64

def set_bg():
    with open("bg.jpg.jpeg", "rb") as f:
        data = f.read()

    encoded = base64.b64encode(data).decode()

    st.markdown(f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }}
    </style>
    """, unsafe_allow_html=True)

set_bg()
st.header("Disease prediction on the basis of symptoms")
Age=st.number_input("Enter your Age")
Gender=st.number_input("Enter your Gender (1 for Male, 0 for Female)")
BP=st.number_input("Enter your blood pressure level")
Hemoglobin=st.number_input("Enter your Hemoglobin level")
Sugar=st.number_input("Enter your Sugar level")
Cholesterol=st.number_input("Enter your Cholesterol level")
BMI=st.number_input("Enter your BMI")
Smoking=st.number_input("Enter your Smoking status (1 for Smoker, 0 for Non-Smoker)")
Alcohol=st.number_input("Enter your Alcohol consumption status (1 for Yes, 0 for No)")
btn=st.button("Predict Disease!")
if btn:
    model=pickle.load(open("Disease.pkl","rb"))
    res=model.predict([[Age,Gender,BP,Hemoglobin,Sugar,Cholesterol,BMI,Smoking,Alcohol]])[0]
    st.markdown(f"Expected Disease : {res}")