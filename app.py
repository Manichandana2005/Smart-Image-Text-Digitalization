import streamlit as st
import os
from preprocess import preprocess_image
from ocr import extract_text
from utils import save_text

st.title("Handwritten Text Recognition")

uploaded_file = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])

if uploaded_file:
    file_path = os.path.join("input_images", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.image(file_path, caption="Uploaded Image")

    processed = preprocess_image(file_path)
    st.image(processed, caption="Processed Image")

    text = extract_text(processed)

    st.subheader("Extracted Text")
    cleaned_text = text.replace("_", " ")
    st.write(cleaned_text)

    save_text(text)
    st.success("Text saved successfully!")