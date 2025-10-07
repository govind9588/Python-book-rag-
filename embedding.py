from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def get_embeddings_from_chunks(chunks):
    embeddings_list = []
    
    for chunk in chunks:
        embedding = embedding_model.embed_query(chunk["content"])

        if hasattr(embedding, "tolist"):
            embedding = embedding.tolist()



        embeddings_list.append({
            "content": chunk["content"],
            "metadata": chunk["metadata"],
            "embedding": embedding
        })
    
    print(f" Created embeddings for {len(embeddings_list)} chunks")
    return embeddings_list

