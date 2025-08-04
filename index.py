# app.py

import os
from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

# Load .env
load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")

# Gemini client (OpenAI-compatible)
client = OpenAI(
    api_key=gemini_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Streamlit UI setup
st.set_page_config(page_title="🌸 Urdu Poetry Generator", layout="centered")

st.markdown("<h1 style='text-align: center;'>🌺 Gemini Urdu Poetry App</h1>", unsafe_allow_html=True)
st.markdown("### ✍️ Write a prompt in English or Urdu to generate a beautiful Urdu poem.")

# Input area
user_prompt = st.text_area("Your Prompt:", placeholder="e.g. Write a poem about flowers in Urdu...", height=150)

if st.button("🎨 Generate Poem"):
    if not user_prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("🌟 Gemini is creating your poem..."):
            try:
                response = client.chat.completions.create(
                    model="gemini-1.5-flash",
                    messages=[
                        {"role": "user", "content": user_prompt}
                    ]
                )
                output = response.choices[0].message.content
                st.success("✅ Poem generated successfully!")
                st.markdown("#### 📝 Urdu Poem:")
                st.markdown(f"<div style='background:#FF69B4;padding:15px;border-radius:10px'>{output}</div>", unsafe_allow_html=True)
            except Exception as e:
                st.error(f"❌ Error: {e}")
