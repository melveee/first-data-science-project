import streamlit as st 
import pandas as pd
import joblib

model=joblib.load("iris_svm_model.pkl")

st.title("🌸 Iris Flower Species Predictor")

sepal_length = st.number_input("Sepal Length", min_value=0.0, max_value=10.0, value=5.1)
sepal_width = st.number_input("Sepal Width", min_value=0.0, max_value=10.0, value=3.5)

petal_length = st.number_input("Petal Length", min_value=0.0, max_value=10.0, value=1.4)
petal_width = st.number_input("Petal Width", min_value=0.0, max_value=10.0, value=0.2)

if st.button("Predict Species"):

    new_flower = pd.DataFrame(
        [[sepal_length, sepal_width, petal_length, petal_width]],
        columns=[
            "sepal_length",
            "sepal_width",
            "petal_length",
            "petal_width"
        ]
    )

    prediction = model.predict(new_flower)
    probability = model.predict_proba(new_flower)

    st.success(f"Predicted Species: {prediction[0]}")

    class_names = model.classes_
    probabilities = probability[0]

    probability_df = pd.DataFrame(
        {
            "Species": class_names,
            "Probability": probabilities * 100
        }
    )

    st.subheader("Prediction Probability")

    probability_df["Probability"] = probability_df["Probability"].round(2)

    st.dataframe(
        probability_df,
        hide_index=True
    )