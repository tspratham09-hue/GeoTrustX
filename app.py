import streamlit as st
import streamlit.components.v1 as components

# Define your custom GeoTrustX SVG logo directly in code
SVG_LOGO = """<svg width="200" height="200" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <rect width="200" height="200" rx="40" fill="#0f172a"/>
  <circle cx="100" cy="100" r="70" fill="none" stroke="#1e293b" stroke-width="6"/>
  <circle cx="100" cy="100" r="45" fill="none" stroke="#334155" stroke-width="4" stroke-dasharray="8 6"/>
  <line x1="100" y1="20" x2="100" y2="180" stroke="#1e293b" stroke-width="3"/>
  <line x1="20" y1="100" x2="180" y2="100" stroke="#1e293b" stroke-width="3"/>
  <line x1="65" y1="65" x2="135" y2="135" stroke="#22c55e" stroke-width="18" stroke-linecap="round"/>
  <line x1="135" y1="65" x2="65" y2="135" stroke="#22c55e" stroke-width="18" stroke-linecap="round"/>
  <circle cx="100" cy="100" r="10" fill="#ffffff"/>
</svg>"""

# Automatically save the SVG string to a file on startup
with open("logo.svg", "w") as f:
    f.write(SVG_LOGO)

# Configure Streamlit page layout (Updated to use logo.svg)
st.set_page_config(
    page_title="GeoTrustX — Trust & Verification Layer",
    page_icon="logo.svg",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Display the logo if the user expands the sidebar
if hasattr(st, "logo"):
    st.logo("logo.svg", icon_image="logo.svg")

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