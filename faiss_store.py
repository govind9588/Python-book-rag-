# faiss_store.py
"""Simple in-memory registry for FAISS indexes keyed by thread_id."""
_store: dict = {}

def set_faiss(thread_id: str, index) -> None:
    _store[thread_id] = index

def get_faiss(thread_id: str):
    return _store.get(thread_id)

def del_faiss(thread_id: str) -> None:
    _store.pop(thread_id, None)
