from sentence_transformers import CrossEncoder
import time
from faiss_database import store_embeddings 
model = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')


def search_documents(db, query, top_k=12):
    """Search for similar documents inside the FAISS db object."""
    start = time.time()
    results = db.similarity_search(query, k=top_k)
    print("FAISS retrieval time:", time.time() - start)


    print(f" Found {len(results)} relevant chunks for query: '{query}'\n")
    for i, doc in enumerate(results, start=1):
        print(f"Result {i}:")
        # print("  Content :", doc.page_content[:200], "..." if len(doc.page_content) > 200 else "")
        # print("  Metadata:", doc.metadata)
        # print("-----------")
        

    return results,query


def reranking(results, query,top_n=2):
    start = time.time()
    pairs = [(query, doc.page_content) for doc in results]
    scores = model.predict(pairs)
    print("Reranking time:", time.time() - start)

    # Combine results with scores and sort
    reranked = sorted(zip(results, scores), key=lambda x: x[1], reverse=True)

    reranked = reranked[:top_n]

    print("Reranked Results:")
    for i, (doc, score) in enumerate(reranked, start=1):
        print(f"Rank {i}: Score = {score:.4f}")
        # print("????????????????????????????????????????????????????????????????????????????????????????????????????????????????????????????????????????????????")
        # print("  Content :", doc.page_content[:200], "..." if len(doc.page_content) > 200 else "")
        # # print("  Metadata:", doc.metadata)
        # print("-----------")

    return reranked



# data = [("apple", 5), ("banana", 2), ("cherry", 8)]
# sorted_data = sorted(data, key=lambda x: x[1], reverse=True)
# print(sorted_data)










