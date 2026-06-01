import streamlit as st
import sqlparse

def inject_custom_css():
    """Inject custom CSS for styling the Streamlit app to look modern."""
    st.markdown("""
        <style>
        /* Main background */
        .stApp {
            background-color: #0e1117;
            color: #fafafa;
        }
        
        /* Headers gradient */
        h1, h2, h3 {
            background: -webkit-linear-gradient(45deg, #FF4B2B, #FF416C);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        /* Textarea customization */
        .stTextArea textarea {
            background-color: #1e1e1e !important;
            color: #d4d4d4 !important;
            font-family: 'Courier New', Courier, monospace;
            border-radius: 8px;
            border: 1px solid #333;
        }
        
        /* Custom Cards for outputs */
        div[data-testid="stExpander"] {
            background-color: #1a1c24;
            border-radius: 10px;
            border: 1px solid #2d303a;
        }
        
        /* Buttons */
        .stButton>button {
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(255, 65, 108, 0.3);
        }
        
        /* Metrics */
        div[data-testid="stMetricValue"] {
            font-size: 2rem;
            color: #4CAF50;
        }
        </style>
    """, unsafe_allow_html=True)

def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if 'current_query' not in st.session_state:
        st.session_state.current_query = ""
    if 'analysis_result' not in st.session_state:
        st.session_state.analysis_result = None
    if 'optimizer_result' not in st.session_state:
        st.session_state.optimizer_result = None

def format_sql(query):
    """Format SQL query string."""
    try:
        return sqlparse.format(query, reindent=True, keyword_case='upper')
    except Exception:
        return query
