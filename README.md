# Project Summary - PDF RAG Assistant

This project implements a PDF RAG assistant system using Python's modular architecture, consisting of the following core components:

1. **Chat Interface**:
   - A web interface using Streamlit for a user-friendly, web-based chat interface.
   - Handles user queries with a local chat stream and session state for history management.

2. **PDF Processing**:
   - A `read_pdf` function that parses a PDF file and extracts text using a LiteParse engine.
   - A `get_chunks` function processes text into chunks with Markdown headers.
   - A `get_docs` function formats and stores the processed chunks into structured documents.

3. **Vector Storage**:
   - A `vectors.py` module that stores PDF documents in a Qdrant client, enabling efficient search and retrieval.
   - The `add_texts_to_collection` function directly adds text to a vector collection.

4. **Main Application**:
   - A `main.py` script that sets up the application architecture, including:
     - Session state management for chat history,
     - File upload and processing,
     - Clear chat history functionality,
     - Search functionality in the vector store.

The system allows users to upload PDFs, process them, store vectors for efficient querying, and interact with an online chat interface for document analysis and retrieval. The modular structure promotes code reuse and scalability, making the system suitable for various applications requiring PDF document processing and retrieval capabilities.


## Using Smaller Models for Local Inference

**Smaller models** like Ollama, LM Studio, or JAN CLI can be used to:

- **Run local inference services locally**  
- **Expose APIs to clients**  
- **Run inference on your own infrastructure**  

These models allow you to run local inference services without hosting on external servers, enabling you to test, deploy, or run inference on your own infrastructure efficiently.  

**Example Tools**:
- **Ollama**: A local Llama model server running locally  
- **LM Studio**: A local model serving for inference  
- **JAN CLI**: Jan CLI for local OpenAI services  

**Alternative Small Language Models to use**
1. MiniCPM5 1B
2. LFM 1.2B
3. LFM 230M
4. LFM 350M
5. Qwen 3.0 0.6B, 1.7B
6. Qwen 3.5 0.8B, 2B
7. Gemma 3 1B
8. Llama 3.2 1B
9. And other models in 0-2B params for low end systems


These tools make it easy to perform local inference and expose models as APIs, making it accessible from anywhere.



# Pros and Cons in the system

## Pros

1. **Fully Local**  
   The system operates entirely within the local environment, reducing latency and enabling real-time processing without reliance on remote servers.

2. **Ultra Fast System**  
   The system leverages small language models (e.g., MiniCPM5-1B) for fast response generation, enabling rapid document processing and analysis.

3. **Minimal Code Complexity**  
   The modular architecture allows for easy integration and reuse of components, with minimal code required for each function.

4. **Efficient Vector Storage**  
   A Qdrant client enables efficient vector storage and search, making it suitable for large-scale PDF document processing.

5. **Scalable and Lightweight**  
   The system can fit within a 1GB constraint, making it ideal for lightweight applications or embedded systems.

## Cons

1. **Limited Scalability**  
   The system's local nature may limit scalability compared to cloud-based solutions, especially for large datasets.

2. **Dependency on LLMs**  
   The use of small embedding models for embedding and retrieval introduces limitations in accuracy and precision when matching similar documents.

3. **Potential Small Language Model Limitations**  
   The system relies on small models, which may not match the capabilities of larger models for advanced tasks such as reasoning or deeper analysis.

4. **Storage and Indexing**  
   The vector storage (Qdrant) introduces some limitations because of using small embedding models, particularly with large or complex data sets, which might require additional infrastructure or optimization.