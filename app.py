
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# Sample dataset
data = {
    "Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Marks": [15, 20, 30, 40, 50, 60, 65, 75, 85, 95]
}

df = pd.DataFrame(data)

# Independent and dependent variables
X = df[["Hours"]]
y = df["Marks"]

# Train Machine Learning Model
model = LinearRegression()
model.fit(X, y)

# Streamlit UI
st.title("Student Marks Prediction")
st.write("Predict your exam marks using Machine Learning")

# User input
hours = st.number_input(
    "Enter Study Hours",
    min_value=0.0,
    max_value=24.0,
    value=5.0
)

# Prediction button
if st.button("Predict Marks"):

    prediction = model.predict(pd.DataFrame({"Hours": [hours]}))

    st.success(f"Predicted Marks: {prediction[0]:.2f}")

# Display dataset
st.subheader("Training Dataset")
st.dataframe(df)

# Model accuracy
st.subheader("Model Performance")
accuracy = model.score(X, y)

st.write(f"R2 Score: {accuracy:.2f}")
