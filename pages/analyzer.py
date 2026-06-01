import streamlit as st
from utils.helpers import inject_custom_css, initialize_session_state, format_sql
from utils.validators import is_valid_sql_basic
from sql_analyzer import SQLAnalyzer
from config import Config

st.set_page_config(page_title="SQL Analyzer", page_icon="🔍", layout="wide")
inject_custom_css()
initialize_session_state()

st.title("🔍 SQL Error Analyzer & Corrector")
st.write("Paste your SQL query below to detect syntax/logical errors, get corrections, and see alternative solutions.")

# Example queries
with st.expander("Show Example Queries"):
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Example: Syntax Error"):
            st.session_state.current_query = "SELEC * FRO Customers WHERE Age > 25"
            st.rerun()
    with col2:
        if st.button("Example: Logical Error (JOIN)"):
            st.session_state.current_query = "SELECT orders.id, customers.name FROM orders LEFT JOIN customers ON orders.id = customers.id"
            st.rerun()

# Text Area
query_input = st.text_area("SQL Query Input", height=200, value=st.session_state.current_query, placeholder="SELECT * FROM table_name...")

col1, col2, col3 = st.columns([1, 1, 4])
analyze_btn = col1.button("🚀 Analyze Query", type="primary")
clear_btn = col2.button("🗑️ Clear")

if clear_btn:
    st.session_state.current_query = ""
    st.session_state.analysis_result = None
    st.rerun()

if analyze_btn:
    if not query_input.strip():
        st.warning("Please enter a SQL query.")
    else:
        # Basic validation
        is_valid, msg = is_valid_sql_basic(query_input)
        if not is_valid:
            st.error(f"Validation Failed: {msg}")
        else:
            with st.spinner("Analyzing query with NVIDIA NIM AI..."):
                analyzer = SQLAnalyzer()
                
                # Check for config
                conf_valid, conf_msg = Config.validate_config()
                if not conf_valid:
                    st.error(f"Cannot analyze: {conf_msg}")
                else:
                    st.session_state.current_query = query_input
                    
                    # Call API
                    result = analyzer.analyze_and_correct(query_input)
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.session_state.analysis_result = result["data"]
                        
                    # Also get alternatives
                    alt_result = analyzer.generate_alternatives(query_input)
                    if "error" not in alt_result:
                        st.session_state.alt_result = alt_result["data"]
                    else:
                        st.session_state.alt_result = None

# Display Results
if st.session_state.analysis_result:
    st.markdown("---")
    st.subheader("📊 Analysis Results")
    
    tab1, tab2 = st.tabs(["Analysis & Correction", "Alternative Solutions"])
    
    with tab1:
        st.markdown(st.session_state.analysis_result)
        
    with tab2:
        if hasattr(st.session_state, 'alt_result') and st.session_state.alt_result:
            st.markdown(st.session_state.alt_result)
        else:
            st.info("No alternative solutions were generated.")
