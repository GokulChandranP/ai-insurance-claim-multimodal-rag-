# AI Insurance Claim Report Generator (Multimodal RAG)

## Overview
An end-to-end AI system that processes insurance claim documents and damage images to automatically generate structured reports using a multimodal RAG pipeline.

## Features
- PDF document processing
- Image understanding using BLIP
- Multimodal AI (text + image)
- Retrieval-Augmented Generation (RAG)
- FastAPI backend
- Streamlit UI

## Tech Stack
- Python
- FastAPI
- Streamlit
- LangChain
- FAISS
- Groq (LLaMA 3)
- Transformers (BLIP)

## Run Locally

pip install -r requirements.txt
uvicorn backend.api:app --reload
streamlit run app/streamlit_app.py