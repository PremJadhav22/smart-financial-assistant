import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

from src.AI_Assistant import ask_data

st.title("🤖 Financial AI Assistant")

question = st.text_input(
    "Ask a question"
)

if st.button("Ask"):

    answer = ask_data(question)

    st.write(answer)