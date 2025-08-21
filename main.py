import streamlit as st
from app.pages.chat_window import render_simple_chat_section,render_chat_with_data_section,clean_session_state
from app.pages.chat_window import render_bots_section
# Include CSS file

with open("static/styles.css", "r") as f:
    css = f"<style>{f.read()}</style>"
    st.markdown(css, unsafe_allow_html=True)

# Initiating NAV
st.sidebar.title("Navigation")
option = st.sidebar.selectbox("Choose an option", ("Bots", "Chat with Data"),on_change=clean_session_state)

if "chat_window" in st.session_state:
    render_simple_chat_section()
elif option == "Bots":
    render_bots_section()
elif option == "Chat with Data":
    render_chat_with_data_section()
