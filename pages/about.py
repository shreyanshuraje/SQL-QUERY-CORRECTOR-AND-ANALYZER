import streamlit as st
from utils.helpers import inject_custom_css

st.set_page_config(page_title="About", page_icon="ℹ️", layout="wide")
inject_custom_css()

st.title("ℹ️ About This Project")
st.markdown("---")

st.markdown("""
### SQL Queries Error Corrector & Analyzer
This application was built to assist students, beginners, developers, and database learners in writing better SQL queries.

#### Tech Stack
- **Frontend**: Streamlit
- **Backend Language**: Python
- **AI Engine**: NVIDIA NIM API (`meta/llama-3.1-8b-instruct`)
- **Parsing**: `sqlparse`

#### Features
- 🔍 **Syntax & Logical Error Detection**
- 🛠️ **AI-Powered Code Correction**
- 💡 **Beginner-Friendly Explanations**
- ⚡ **Query Performance Optimizer**
- 📚 **SQL Learning Mode**

#### Why use this?
Learning SQL can be tricky because standard database error messages are often cryptic (e.g., "Syntax error near 'JOIN'"). This tool bridges that gap by using advanced AI to not only find the error but explain *why* it happened and *how* to prevent it in the future.

---
*Created with ❤️ for SQL Learners everywhere.*
""")
