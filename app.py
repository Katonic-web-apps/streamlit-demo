import streamlit as st

st.set_page_config(page_title="Katonic Streamlit Demo", page_icon="📊")

st.title("Katonic Streamlit Demo")
st.write("This Streamlit app is live on Katonic App Studio.")

name = st.text_input("Your name", value="world")
st.success(f"Hello {name or 'there'}! 👋")

col1, col2 = st.columns(2)
col1.metric("Requests", 128, delta=12)
col2.metric("Latency (ms)", 42, delta=-5)

st.caption("Minimal Streamlit app deployed on Katonic App Studio.")
