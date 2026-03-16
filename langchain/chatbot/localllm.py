from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import streamlit as st
import os

load_dotenv()

os.environ['LANGSMITH_TRACING'] = 'true'
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")


prompt = ChatPromptTemplate.from_messages([
    ("system","You are a helpfull assistant. Please response user quries."),
    ("user","Question:{question}")
])

llm = Ollama(model = "phi3:mini")

output = StrOutputParser()

chain = prompt | llm | output

st.title("langchain basic level chabot using ollama")
input_text = st.text_input("Ask your question")

if input_text:
    st.write(chain.invoke({"question":input_text}))
    