import os
from dotenv import load_dotenv
# from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
# from langchain_core.messages import HumanMessage,SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
model=ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=api_key
)

while True:
    user=input("user:")
    if user.lower()=="exit":
        print("done buddy")
        break
    
    response=model.invoke(user)
    print(response.content)










# import os
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# # Load env vars
# load_dotenv()

# api_key = os.getenv("GEMINI_API_KEY")

# # ✅ Explicitly pass API key
# llm = ChatGoogleGenerativeAI(
#     model="gemini-1.5-flash",
#     google_api_key=api_key
# )

# # Test call
# response = llm.invoke("Explain LangChain in simple terms")
# print("Gemini says:\n", response.content)




# chattemplate=ChatPromptTemplate.from_messages([                       
#     ("system", "you are a helpful {domain} expert"),
#     MessagesPlaceholder(variable_name="chat_history"),
#     ("human", "explain in simple terms what is {topic}")
#     # SystemMessage(content='you are helpul {domain}expert'),
#     # HumanMessage(content='explain in simple term what is {topic}')
# ]
# )

# prompt=chattemplate.invoke({
#     "domain":"study",
#     "topic":"genai",
#     "chat_history": [] })

# os.environ["GOOGLE_API_KEY"] = "GEMINI_API_KEY"
# llm = ChatGoogleGenerativeAI(model="gemini-pro")
# response = llm.invoke(prompt)
# print(response.content)






