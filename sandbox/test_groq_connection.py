from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="llama-3.1-8b-instant")

response = llm.invoke("Say Hello in 5 different languages.")

print("Response: ", response.content)
print("Groq connection successful!")
