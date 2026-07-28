import streamlit as st
import streamlit.components.v1 as components

# Configure Streamlit page layout
st.set_page_config(
    page_title="GeoTrustX — Trust & Verification Layer",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide default Streamlit padding, header, and footer
st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        div.block-container {
            padding: 0rem !important;
            max-width: 100% !important;
        }
        iframe {
            width: 100% !important;
            height: 100vh !important;
        }
    </style>
""", unsafe_allow_html=True)

# Read and render dashboard.html
with open("dashboard.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=1000, scrolling=True)
