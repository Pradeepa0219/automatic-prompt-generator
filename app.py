import streamlit as st

st.set_page_config(page_title="AI Prompt Generator", page_icon="🎨")

st.title("🎨 Automatic Prompt Generator for Designers")
st.write("Generate professional AI image prompts for Midjourney, DALL·E, and Stable Diffusion")

subject = st.text_input("Enter Subject", placeholder="e.g., futuristic city, tiger, logo")

style = st.selectbox(
    "Select Art Style",
    ["Realistic", "Anime", "Watercolor", "Cinematic", "3D Render", "Minimalist"]
)

mood = st.selectbox(
    "Select Mood",
    ["Bright", "Dark", "Soft", "Dramatic", "Dreamy"]
)

if st.button("Generate Prompt"):
    if subject.strip() == "":
        st.warning("Please enter a subject")
    else:
        prompt = f"""
A high-quality {style.lower()} style image of {subject},
with a {mood.lower()} mood,
ultra-detailed, sharp focus,
cinematic lighting, professional composition,
4K resolution, trending on artstation
        """
        st.success("Prompt Generated Successfully!")
        st.code(prompt)

st.caption("Designed for Prompt Engineering Internship Project")
