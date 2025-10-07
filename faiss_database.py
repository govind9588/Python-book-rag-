# from langchain_community.vectorstores import FAISS
# from langchain.docstore.document import Document
# from hash import get_file_id

# def store_embeddings(embeddings_list, pdf_path,embedding_model, index_path="faiss_index"):


#       docs = [
#         Document(page_content=item["content"], metadata=item["metadata"])
#         for item in embeddings_list
#     ]
#       db = FAISS.from_documents(docs, embedding_model)
#       db.save_local(index_path)
#       print(f"Stored {len(docs)} documents in FAISS at '{index_path}'")
#       return db

from langchain_community.vectorstores import FAISS
from langchain.docstore.document import Document
import os
from hash import get_file_id

def store_embeddings(embeddings_list, pdf_path, embedding_model, index_path="faiss_index"):
    file_id = get_file_id(pdf_path)

    # Load existing DB if exists
    if os.path.exists(index_path):
        db = FAISS.load_local(index_path, embedding_model, allow_dangerous_deserialization=True)
        
        # Check if file_id already stored
        existing_ids = [doc.metadata.get("file_id") for doc in db.docstore._dict.values()]
        if file_id in existing_ids:
            print(f" Already stored: {pdf_path}")
            return db
    else:
        db = None

    # Create Documents with file_id in metadata
    docs = [
        Document(
            page_content=item["content"],
            metadata={**item["metadata"], "file_id": file_id}
        )
        for item in embeddings_list
    ]

    # If DB exists, add new docs; otherwise create new DB
    if db:
        db.add_documents(docs)
    else:
        db = FAISS.from_documents(docs, embedding_model)

    db.save_local(index_path)
    print(f" Stored {len(docs)} documents in FAISS at '{index_path}'")
    return db
