import streamlit as st
from main import main  # Refactor main.py into callable functions for UI use

st.title("Smart Email Prioritizer & Summarizer")

# Call your processing function (you may want to modify it to return instead of print)
emails = main()  # Modify main to return processed_emails list

for e in emails:
    st.header(e['subject'])
    st.write(f"From: {e['from']}")
    st.write(f"Category: {e['category']}")
    st.write(f"Summary: {e['summary']}")
    st.markdown('---')
