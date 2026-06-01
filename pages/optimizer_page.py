import streamlit as st
from utils.helpers import inject_custom_css, initialize_session_state
from utils.validators import is_valid_sql_basic
from optimizer import QueryOptimizer
from config import Config

st.set_page_config(page_title="Query Optimizer", page_icon="⚡", layout="wide")
inject_custom_css()
initialize_session_state()

st.title("⚡ SQL Query Performance Optimizer")
st.write("Analyze the execution cost and find performance bottlenecks in your queries.")

query_input = st.text_area("Enter SQL query to optimize", height=200, value=st.session_state.current_query, placeholder="SELECT * FROM massive_table WHERE ...")

if st.button("🚀 Analyze Performance", type="primary"):
    if not query_input.strip():
        st.warning("Please enter a SQL query.")
    else:
        is_valid, msg = is_valid_sql_basic(query_input)
        if not is_valid:
            st.error(f"Validation Failed: {msg}")
        else:
            conf_valid, conf_msg = Config.validate_config()
            if not conf_valid:
                st.error(f"Cannot optimize: {conf_msg}")
            else:
                with st.spinner("Analyzing performance bottlenecks..."):
                    optimizer = QueryOptimizer()
                    result = optimizer.analyze_performance(query_input)
                    
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.session_state.optimizer_result = result["data"]

if st.session_state.optimizer_result:
    st.markdown("---")
    st.markdown(st.session_state.optimizer_result)
