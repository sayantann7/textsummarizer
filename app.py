import streamlit as st
import os
from src.textSummarizer.pipeline.prediction_pipeline import PredictionPipeline

st.set_page_config(page_title="Text Summarizer", page_icon="📝", layout="wide")

st.title("📝 Text Summarizer Application")
st.markdown("Easily summarize your long texts into concise key points.")

# Sidebar
with st.sidebar:
    st.header("Admin Actions")
    st.write("Trigger full model training pipeline from here.")
    if st.button("Start Training Model"):
        with st.spinner("Training in progress... Please wait."):
            try:
                # Triggers the main.py script which runs the training pipeline
                os.system("python main.py")
                st.success("Training successful !!")
            except Exception as e:
                st.error(f"Error Occurred: {e}")

# Prediction/Summarization
st.subheader("Summarize your Text")
input_text = st.text_area("Enter the text you want to summarize:", height=250)

if st.button("Summarize"):
    if input_text.strip():
        with st.spinner("Summarizing..."):
            try:
                obj = PredictionPipeline()
                summary = obj.predict(input_text)

                st.success("Summarization complete!")
                st.subheader("Summary Result:")
                st.info(summary)

            except Exception as e:
                st.error(f"An error occurred during prediction: {e}")
    else:
        st.warning("Please enter some text to summarize.")

