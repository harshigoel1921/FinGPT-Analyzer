import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

def analyze_document(text_content):
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=os.getenv("GOOGLE_API_KEY"))
    template = "Analyze the following financial text and list 3 strengths and 3 risks: {context}"
    prompt = PromptTemplate.from_template(template)
    chain = prompt | llm
    return chain.invoke({"context": text_content}).content
