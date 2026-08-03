import os
import tempfile
from pathlib import Path

import streamlit as st

from src.chat import stream_local_completion
from src.chunks import get_chunks, get_docs, read_pdf
from src.vectors import add_texts_to_collection, search

# Set page configuration
st.set_page_config(page_title="PDF RAG Assistant", page_icon="📚", layout="wide")


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize document processing state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = False

if "processed_filename" not in st.session_state:
    st.session_state.processed_filename = None


with st.sidebar:
    st.header("📄 Document Upload")
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    if uploaded_file is not None:
        st.info(uploaded_file.name)
        # Use tempfile to create a secure temporary file path
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=os.path.splitext(uploaded_file.name)[1]
        ) as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            tmp_file_path = tmp_file.name

            # Pass tmp_file_path to your function
            st.write(f"Temporary file created at: {tmp_file_path}")

    if uploaded_file and (st.session_state.processed_filename != uploaded_file.name):
        with st.spinner("Processing PDF & indexing vectors..."):
            try:
                text = read_pdf(tmp_file_path)
                chunks = get_chunks(text)
                docs = get_docs(chunks)

                vector_store = add_texts_to_collection(uploaded_file.name, docs)

                # Store in session state
                if vector_store is True:
                    st.session_state.vector_store = True

                st.session_state.processed_filename = uploaded_file.name

                st.success(f"Indexed **{uploaded_file.name}** successfully!")

                os.remove(tmp_file_path)
            except Exception as e:
                st.error(f"Error processing PDF: {str(e)}")

    # Clear chat button
    st.divider()
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# -----------------------------------------------------------------------------
# 4. MAIN CHAT INTERFACE
# -----------------------------------------------------------------------------

st.title("📚 PDF RAG Chat Assistant")

# Display past chat messages from session state
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input block
if prompt := st.chat_input("Ask a question about your uploaded document..."):
    # 1. Check if vector store exists
    if st.session_state.vector_store is False:
        st.warning("Please upload and index a PDF document in the sidebar first.")
        st.stop()

    # 2. Append & display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 3. Generate & stream assistant response
    with st.chat_message("assistant"):
        # `st.write_stream` renders generator chunks as they arrive
        response_generator = stream_local_completion(
            model_name="MiniCPM5-1B-Q4_K_M",
            query=prompt,
            context=search(
                query=prompt, collection_name=str(st.session_state.processed_filename)
            ),
        )
        full_response = st.write_stream(response_generator)

    # 4. Append final assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
