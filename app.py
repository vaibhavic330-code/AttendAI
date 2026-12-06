
import streamlit as st
import httpx

st.set_page_config(
    page_title="SnapClass Connection Test",
    layout="wide"
)

st.title("SnapClass - Supabase Connection Test")

try:
    url = st.secrets["SUPABASE_URL"].strip()

    st.write("Testing Supabase connection...")

    response = httpx.get(url, timeout=20)

    st.success("Supabase hostname is reachable!")
    st.write("HTTP Status:", response.status_code)

except httpx.ConnectError as e:
    st.error("Connection Error")
    st.code(repr(e))

except Exception as e:
    st.error("Other Error")
    st.code(repr(e))

st.stop()
