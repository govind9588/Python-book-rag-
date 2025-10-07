from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyMuPDFLoader

def get_all_pages(pdf_path):
    print("---------------",pdf_path)
    loader = PyMuPDFLoader(pdf_path)
    pages = loader.load()
    
    for i, page in enumerate(pages):
        page.metadata["source_page"] = i + 1
        
    return pages  
        
def pages_chunks(pages,pdf_path):
    all_chunks=[]
    print(f"Total pages in PDF: {len(pages)}")
    text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
    separators=["\n\n", "\n", " ", ""],
    )
    chunks = text_splitter.split_documents(pages)
    
    for i, chunk in enumerate(chunks):
        all_chunks.append({
            "content": chunk.page_content,
            "metadata": {
                "chunk_number": i + 1,                             
                "page_number": chunk.metadata.get("source_page"),    
                "source_file": pdf_path
            }
        })
        
    return all_chunks



def get_all_chunks(pdf_path):
    pages = get_all_pages(pdf_path)
    chunks=pages_chunks(pages,pdf_path)
    
    return chunks


if __name__ == "__main__":
    pdf_path = "src/let-us-python-by-yashavant-kanetkar.pdf"
    chunks = get_all_chunks(pdf_path)
    print(f"Total chunks created: {len(chunks)}")
    for c in chunks[:5]:  # preview first 3 chunks
        print(c)