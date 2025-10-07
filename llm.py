import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain_core.callbacks import StreamingStdOutCallbackHandler

load_dotenv()

def llm_stream(context, question):
    api_key = os.getenv("GEMINI_API_KEY")

    model = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        google_api_key=api_key,
        model_kwargs={"streaming": True},
        callbacks=[StreamingStdOutCallbackHandler()]
    )

    prompt = PromptTemplate.from_template("""
    You are an expert assistant. Use the provided context to answer the question. 
    If the answer is not in the context, say you don't know.

    Context:
    {context}

    Question: {question}

    Answer:
    """)

    chain = prompt | model

    # This will stream the response to stdout as it's generated
    result = chain.invoke({"context": context, "question": question})
    return result.content
