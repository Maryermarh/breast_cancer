import streamlit as st
import pickle
import numpy as np

# Load the model

model = pickle.load(open("stroke_model.pkl", "rb"))

st.title("Breast Cancer Prediction App")

# Collect user inputs
input_data = {
    "mean_radius": st.number_input("Mean Radius"),
    "mean_texture": st.number_input("Mean Texture"),
    "mean_perimeter": st.number_input("Mean Perimeter"),
    "mean_area": st.number_input("Mean Area"),
    "mean_smoothness": st.number_input("Mean Smoothness"),
    "mean_compactness": st.number_input("Mean Compactness"),
    "mean_concavity": st.number_input("Mean Concavity"),
    "mean_concave_points": st.number_input("Mean Concave Points"),
    "mean_symmetry": st.number_input("Mean Symmetry"),
    "mean_fractal_dimension": st.number_input("Mean Fractal Dimension"),
    "radius_error": st.number_input("Radius Error"),
    "texture_error": st.number_input("Texture Error"),
    "perimeter_error": st.number_input("Perimeter Error"),
    "area_error": st.number_input("Area Error"),
    "smoothness_error": st.number_input("Smoothness Error"),
    "compactness_error": st.number_input("Compactness Error"),
    "concavity_error": st.number_input("Concavity Error"),
    "concave_points_error": st.number_input("Concave Points Error"),
    "symmetry_error": st.number_input("Symmetry Error"),
    "fractal_dimension_error": st.number_input("Fractal Dimension Error"),
    "worst_radius": st.number_input("Worst Radius"),
    "worst_texture": st.number_input("Worst Texture"),
    "worst_perimeter": st.number_input("Worst Perimeter"),
    "worst_area": st.number_input("Worst Area"),
    "worst_smoothness": st.number_input("Worst Smoothness"),
    "worst_compactness": st.number_input("Worst Compactness"),
    "worst_concavity": st.number_input("Worst Concavity"),
    "worst_concave_points": st.number_input("Worst Concave Points"),
    "worst_symmetry": st.number_input("Worst Symmetry"),
    "worst_fractal_dimension": st.number_input("Worst Fractal Dimension")
}
# Add all other features here in the same order you trained the model

if st.button("Predict"):
    # Arrange features in the correct order
    input_list = [
        input_data["mean_radius"],
        input_data["mean_texture"],
        input_data["mean_perimeter"],
        input_data["mean_area"],
        input_data["mean_smoothness"],
        input_data["mean_compactness"],
        input_data["mean_concavity"],
        input_data["mean_concave_points"],
        input_data["mean_symmetry"],
        input_data["mean_fractal_dimension"],
        input_data["radius_error"],
        input_data["texture_error"],
        input_data["perimeter_error"],
        input_data["area_error"],
        input_data["smoothness_error"],
        input_data["compactness_error"],
        input_data["concavity_error"],
        input_data["concave_points_error"],
        input_data["symmetry_error"],
        input_data["fractal_dimension_error"],
        input_data["worst_radius"],
        input_data["worst_texture"],
        input_data["worst_perimeter"],
        input_data["worst_area"],
        input_data["worst_smoothness"],
        input_data["worst_compactness"],
        input_data["worst_concavity"],
        input_data["worst_concave_points"],
        input_data["worst_symmetry"],
        input_data["worst_fractal_dimension"]
    ]
    
    prediction = model.predict([input_list])[0]
    st.write("Prediction:", prediction)
    
    # Output
    if prediction == 0:
        st.success("Prediction: Benign")
    else:
        st.error("Prediction: Malignant")
