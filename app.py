import streamlit as st
from rag.ingest import ingest_documents
from agents.support_agent import run_support
from agents.sales_agent import run_sales
from agents.ops_agent import run_ops
from agents.analytics_agent import run_analytics
from utils.memory import init_memory, add_message, get_history
from utils.helpers import format_output

st.set_page_config(page_title="BizPilot AI", layout="wide")

init_memory()

st.sidebar.title("Upload Business Documents")
uploaded_files = st.sidebar.file_uploader("Upload PDFs, CSV, TXT", accept_multiple_files=True)

if st.sidebar.button("Ingest Documents") and uploaded_files:
    ingest_documents(uploaded_files)
    st.sidebar.success("Documents Ingested")

tab1, tab2, tab3, tab4 = st.tabs(["Support", "Sales", "Operations", "Analytics"])

with tab1:
    query = st.text_input("Customer Query")
    if st.button("Run Support"):
        result = run_support(query)
        add_message("assistant", result)
        st.write(format_output(result))

with tab2:
    query = st.text_input("Sales Task")
    if st.button("Run Sales"):
        result = run_sales(query)
        add_message("assistant", result)
        st.write(format_output(result))

with tab3:
    query = st.text_input("Operations Task")
    if st.button("Run Ops"):
        result = run_ops(query)
        add_message("assistant", result)
        st.write(format_output(result))

with tab4:
    csv_file = st.file_uploader("Upload CSV for Analytics")
    query = st.text_input("Analytics Question")
    if st.button("Run Analytics") and csv_file:
        result = run_analytics(csv_file, query)
        st.write(format_output(result))