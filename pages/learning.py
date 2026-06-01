import streamlit as st
from utils.helpers import inject_custom_css
from learning_module import get_learning_topics

st.set_page_config(page_title="SQL Learning", page_icon="📚", layout="wide")
inject_custom_css()

st.title("📚 SQL Learning Mode")
st.write("Master the basics of SQL with clear explanations and examples.")

topics = get_learning_topics()

# Sidebar for navigation within the learning module
st.sidebar.title("Topics")
selected_topic = st.sidebar.radio("Choose a concept to learn:", list(topics.keys()))

st.markdown("---")

if selected_topic:
    topic_data = topics[selected_topic]
    
    st.header(topic_data["title"])
    st.markdown(f"**Description:** {topic_data['description']}")
    
    st.subheader("📝 Syntax")
    st.code(topic_data["syntax"], language="sql")
    
    st.subheader("💡 Example")
    st.code(topic_data["example"], language="sql")
    
    st.markdown("---")
    st.info("💡 **Pro Tip**: Try modifying this example in the Analyzer page to see how the AI responds!")
