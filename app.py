
import streamlit as st
import httpx

st.set_page_config(
    page_title="SnapClass API Test",
    layout="wide"
)

st.title("SnapClass - Supabase API Test")

try:
    url = st.secrets["SUPABASE_URL"].strip()
    key = st.secrets["SUPABASE_KEY"].strip()

    st.write("Testing Supabase REST API connection...")

    response = httpx.get(
        f"{url}/rest/v1/",
        headers={
            "apikey": key,
            "Authorization": f"Bearer {key}"
        },
        timeout=20
    )

    st.write("HTTP Status:", response.status_code)
    st.code(response.text[:1000])

    if response.status_code == 200:
        st.success("Supabase REST API is reachable!")

    elif response.status_code in (401, 403):
        st.error("API key or permissions issue.")

    else:
        st.warning("Check the API response above.")

except Exception as e:
    st.error("Error")
    st.code(repr(e))

st.stop()
