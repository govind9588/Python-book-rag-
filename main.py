# from chunkking import get_all_chunks
# from embedding import get_embeddings_from_chunks, embedding_model
# from faiss_database import store_embeddings
# from retriver import search_documents
# from prompt import prepare_context
# from llm import llm_stream
# from retriver import reranking
# import time

# def main(pdf_path):
#     query ="Explain python class and objects"
#     # chunks = get_all_chunks(pdf_path)
#     # chunk_embeddings = get_embeddings_from_chunks(chunks)
#     chunk_embeddings="0"
#     start = time.time()
#     database=store_embeddings(chunk_embeddings,pdf_path, embedding_model, index_path="faiss_index")
    
#     retrieved_docs,query=search_documents(database,query)
#     print("FAISS retrieval time:", time.time() - start)

#     start = time.time()
#     reranked=reranking(retrieved_docs,query)
#     print("Reranking time:", time.time() - start)
#     # print("working fine",reranked)
#     context = prepare_context(reranked)
#     # print("-------------------------------------",context)
#     start = time.time()
#     result = llm_stream(context, query)
#     print("LLM response time:", time.time() - start)

#     # print(chunk_embeddings[0]["metadata"])
#     # print(len(chunk_embeddings[0]["embedding"])) 
#     # print("-------_____--------------",database)
#     # print("------------------------result",retrieved_docs)
#     print("final result___-----------",result)

# # main.py

from rag_pipeline import run_rag_pipeline

def main():
    pdf_path = "src/let-us-python-by-yashavant-kanetkar.pdf"
    query = "Explain python class and objects"
    answer = run_rag_pipeline(pdf_path, query)
    print("Final Answer:\n", answer)

if __name__ == "__main__":
    main()





# if __name__ == "__main__":
#     pdf_path = "src/let-us-python-by-yashavant-kanetkar.pdf"
#     main(pdf_path)