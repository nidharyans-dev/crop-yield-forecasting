import streamlit as st

def apply_custom_styles():
    """Apply custom CSS styles to the Streamlit app with a background image."""
    st.markdown("""
        <style>
        .stApp {
            max-width: 1200px;
            margin: 0 auto;
            background-image: url("background.jpg");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }
        
        .stButton button {
            width: 100%;
            border-radius: 5px;
            height: 3em;
            background-color: #4CAF50;
            color: white;
            font-weight: bold;
        }
        
        .stTextInput input, .stDateInput input, .stSelectbox select {
            border-radius: 5px;
        }

        /* Custom card styling */
        div[data-testid="stVerticalBlock"] {
            gap: 0.5rem;
        }
        
        /* Metrics styling */
        div[data-testid="metric-container"] {
            background-color: rgba(240, 242, 246, 0.8);
            border-radius: 5px;
            padding: 10px;
            margin-bottom: 10px;
        }
        
        /* Header styling */
        h1 {
            color: #1E88E5;
            font-size: 2.5rem;
            margin-bottom: 2rem;
        }
        
        h2 {
            color: #333;
            font-size: 1.8rem;
            margin-bottom: 1rem;
        }
        
        /* Form styling */
        div[data-testid="stForm"] {
            background-color: rgba(248, 249, 250, 0.8);
            padding: 1rem;
            border-radius: 10px;
        }
        </style>
    """, unsafe_allow_html=True)