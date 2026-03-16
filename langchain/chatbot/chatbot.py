from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import streamlit as st
import os

load_dotenv()


os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.environ['LANGSMITH_TRACING'] = 'true'
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")


prompt = ChatPromptTemplate.from_messages([
    ("system","You are a helpfull assistant. Please response user quries."),
    ("user","Question:{question}")
])

llm = GoogleGenerativeAI(model = "gemini-2.5-flash")

output = StrOutputParser()

chain = prompt | llm | output

st.title("langchain basic level chabot google ai")
input_text = st.text_input("Ask your question")

if input_text:
    st.write(chain.invoke({"question":input_text}))
