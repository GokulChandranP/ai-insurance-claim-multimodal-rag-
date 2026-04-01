import streamlit as st
import requests

st.title("AI Insurance Claim Analyzer (Multimodal)")

pdf = st.file_uploader("Upload PDF", type=["pdf"])
image = st.file_uploader("Upload Damage Image", type=["jpg", "png"])

if pdf and image:
    if st.button("Generate Report"):

        response = requests.post(
            "http://localhost:8000/generate-report/",
            files={
        "pdf": ("file.pdf", pdf.getvalue(), "application/pdf"),
        "image": ("image.jpg", image.getvalue(), "image/jpeg")
    }
        )

        result = response.json()

        st.subheader(" Image Understanding")
        st.write(result["image_caption"])

        st.subheader(" AI Report")
        st.write(result["report"])