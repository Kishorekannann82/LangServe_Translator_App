import streamlit as st
import requests
# pip install stremlit requests
# Page config

st.set_page_config(
    page_title="AI Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Kishorelytics AI Translator")
st.caption("Powered by LangServe + Groq")


# User inputs

language = st.selectbox(
    "Select target language",
    ["Hindi", "Tamil", "French", "German"]
)

text = st.text_area(
    "Enter text to translate",
    height=150
)


# Translate button logic

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text")
    else:
        with st.spinner("Translating..."):
            try:
                response = requests.post(
                    "http://localhost:8000/chain/invoke",
                    json={
                        "input": {   # REQUIRED by LangServe
                            "language": language,
                            "text": text
                        }
                    },
                    timeout=60
                )

                data = response.json()

                
                if isinstance(data, dict) and "output" in data:
                    st.success(data["output"])

                    
                    st.balloons()
                else:
                    st.error("Unexpected response format")

            except Exception as e:
                st.error(f"Error connecting to server: {e}")
