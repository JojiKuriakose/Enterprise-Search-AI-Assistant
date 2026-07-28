from __future__ import annotations

from typing import Any, Dict

import requests
import streamlit as st

st.set_page_config(page_title="RAG", page_icon="", layout="wide")

st.title("Company Knowledge Assistant")
st.caption("Ingest company knowledge data through the API, retrieve the best matches, and view the generated answer.")

API_BASE_URL = st.secrets["api"]["backend_url"]

if "ingestion_summary" not in st.session_state:
    st.session_state.ingestion_summary = {}
if "last_answer" not in st.session_state:
    st.session_state.last_answer = ""
if "last_sources" not in st.session_state:
    st.session_state.last_sources = []


def call_ingest_api() -> Dict[str, Any]:
    #files = None
    #if uploaded_file is not None:
    #    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "text/csv")}

    response = requests.post(f"{API_BASE_URL}/ingest",timeout=120)
    response.raise_for_status()
    payload = response.json()
    if payload.get("result"):
        return payload["result"]
    raise RuntimeError(payload.get("message", "Unknown ingest error"))


def call_query_api(query: str,ctg:str) -> Dict[str, Any]:
    response = requests.post(f"{API_BASE_URL}/answer",json={"question": query,"category":ctg},timeout=120)
    response.raise_for_status()
    return response.json()


with st.sidebar:
    st.header("Data ingestion")
    #uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
    if st.button("Ingest data", width="stretch"):
        with st.spinner("Ingesting..."):
            try:
                summary = call_ingest_api()
                st.session_state.ingestion_summary = summary
                st.session_state.last_answer = ""
                st.session_state.last_sources = []
                st.success(f"Ingestion Successful")
            except Exception as exc:
                st.error(f"Ingestion failed: {exc}")

    if st.session_state.ingestion_summary:
        st.caption("Current ingest status")
        st.metric("Documents", st.session_state.ingestion_summary.get("documents", 0))
        st.metric("Chunks", st.session_state.ingestion_summary.get("chunks", 0))
        #st.caption(st.session_state.ingestion_summary.get("source", "No source"))

    st.divider()
    st.caption("Backend endpoint: {API_BASE_URL}")


col1, col2 = st.columns([1.3, 0.7])

with col1:
    #st.subheader("Ask a question about your company documents.")
    col5,col6=st.columns([0.65,0.65])
    with col5:
        category=st.selectbox("**Documents Category**", ["announcements", "faqs", "guides","handbooks","policies"],index=None,placeholder="Select a category...")
    query = st.text_area(
        "**Ask a question about your company documents.**",
        placeholder="Example: How many PTO days are full-time employees entitled to in a calendar year?",
        height=140,
    )

    col3, col4=st.columns([0.65,0.65])
    with col3:
        if st.button("Generate answer",type="primary", width="stretch"):
            if not query.strip() or not category:
                with col1:
                    st.warning("select a category if not selected or enter a question if not entered...")
            else:
                with st.spinner("Retrieving evidence and generating an answer..."):
                    try:
                        payload = call_query_api(query,category)
                        st.session_state.last_answer = payload.get("answer", "")
                        st.session_state.last_sources = payload.get("sources", [])
                    except Exception as exc:
                        st.error(f"Query failed: {exc}")
    with col4:
        # Clear history button
        if st.button("🗑️ **Clear**",type="secondary",width="stretch"):
            st.session_state.last_answer = ""
            st.session_state.last_sources = []
            st.rerun()
with col2:
    st.subheader("Latest ingest summary")
    if st.session_state.ingestion_summary:
        st.info(
            #f"Loaded {st.session_state.ingestion_summary.get('documents', 0)} documents from {st.session_state.ingestion_summary.get('source', 'unknown source')}."
            f"Loaded {st.session_state.ingestion_summary.get('documents', 0)} documents and {st.session_state.ingestion_summary.get('chunks', 0)} chunks."
        )
    else:
        st.info("No ingestion has been completed yet.")

    
if st.session_state.last_answer:
    st.subheader("Generated answer")
    st.markdown(f"<div style='padding: 1rem; border-left: 4px solid #4f46e5; background: #f8fafc; border-radius: 0.5rem;'> {st.session_state.last_answer} </div>", unsafe_allow_html=True)

if st.session_state.last_sources:
    st.subheader("Answer Sources")
    st.markdown(f"<div style='padding: 1rem; border-left: 4px solid #4f46e5; background: #f8fafc; border-radius: 0.5rem;'> {st.session_state.last_sources} </div>", unsafe_allow_html=True)
