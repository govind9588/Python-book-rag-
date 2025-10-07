# rag_pipeline.py

from chunkking import get_all_chunks
from embedding import get_embeddings_from_chunks, embedding_model
from faiss_database import store_embeddings
from retriver import search_documents, reranking
from prompt import prepare_context
from llm import llm_stream

def run_rag_pipeline(pdf_path, query):
    # Step 1: Chunk and embed
    # chunks = get_all_chunks(pdf_path)
    # chunk_embeddings = get_embeddings_from_chunks(chunks)
    chunk_embeddings=0
    database = store_embeddings(chunk_embeddings, pdf_path, embedding_model, index_path="faiss_index")

    # Step 2: Retrieve and rerank
    retrieved_docs, query = search_documents(database, query)
    reranked = reranking(retrieved_docs, query)
    context = prepare_context(reranked)

    # Step 3: Get LLM response
    result = llm_stream(context, query)
    return result
