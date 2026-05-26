import pandas as pd
import streamlit as st
import pickle as pk

model = pk.load(open("logisticregression.pkl","rb"))
st.header("Early Stage Diabetes Predicition")
Age = st.slider("Age" ,0,100)
Gender = st.selectbox("Gender",["Female","Male"])
Polyuria = st.selectbox("Polyuria",["Yes","No"])
Polydipsia = st.selectbox("Polydipsia",["Yes","No"])
sudden_weight_loss = st.selectbox("sudden_weight_loss",["Yes","No"])
weakness = st.selectbox("weakness",["Yes","No"])
Polyphagia = st.selectbox("Polyphagia",["Yes","No"])
Genital_thrush = st.selectbox("Genital_thrush",["Yes","No"])
visual_blurring = st.selectbox("visual_blurring",["Yes","No"])
Itching = st.selectbox("Itching",["Yes","No"])
Irritability = st.selectbox("Irritability",["Yes","No"])
delayed_healing = st.selectbox("delayed_healing",["Yes","No"])
partial_paresis = st.selectbox("partial_paresis",["Yes","No"])
muscle_stiffness = st.selectbox("muscle_stiffness",["Yes","No"])
Alopecia = st.selectbox("Alopecia",["Yes","No"])
Obesity = st.selectbox("Obesity",["Yes","No"])

if Gender == "Female" :
    Gender_s = 1
else:
    Gender_s = 0
if Polyuria == "Yes":
    Polyuria_s = 1
else:
    Polyuria_s = 0
if Polydipsia == "Yes":
    Polydipsia_s = 1
else:
    Polydipsia_s = 0
if sudden_weight_loss == "Yes":
    sudden_weight_loss_s = 1
else:
    sudden_weight_loss_s = 0
if weakness == "Yes":
    weakness_s = 1
else:
    weakness_s = 0
if Polyphagia == "Yes":
    Polyphagia_s = 1
else:
    Polyphagia_s = 0
if Genital_thrush == "Yes":
    Genital_thrush_s = 1
else:
    Genital_thrush_s = 0
if visual_blurring == "Yes":
    visual_blurring_s = 1
else:
    visual_blurring_s = 0
if Itching == "Yes":
    Itching_s = 1
else:
    Itching_s = 0
if Irritability == "Yes":
    Irritability_s = 1
else:
    Irritability_s = 0
if delayed_healing == "Yes":
    delayed_healing_s = 1
else:
    delayed_healing_s = 0
if partial_paresis == "Yes":
    partial_paresis_s = 1
else:
    partial_paresis_s = 0
if muscle_stiffness == "Yes":
    muscle_stiffness_s = 1
else:
    muscle_stiffness_s = 0
if Alopecia == "Yes":
    Alopecia_s = 1
else:
    Alopecia_s = 0
if Obesity == "Yes":
    Obesity_s = 1
else:
    Obesity_s = 0
if st.button("Predict"):
 pred_data = pd.DataFrame([[Age,Gender_s,Polyuria_s,Polydipsia_s,sudden_weight_loss_s,weakness_s,Polyphagia_s,Genital_thrush_s,visual_blurring_s,Itching_s,Irritability_s,delayed_healing_s,partial_paresis_s,muscle_stiffness_s,Alopecia_s,Obesity_s]],columns=['Age','Gender','Polyuria','Polydipsia','sudden_weight_loss','weakness','Polyphagia','Genital_thrush','visual_blurring','Itching','Irritability','delayed_healing','partial_paresis','muscle_stiffness','Alopecia','Obesity']) 
 predict = model.predict(pred_data)
 if predict[0] == 1:
     st.markdown("Positive")
 else:
     st.markdown("Negative")