from fastapi import FastAPI
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.llms import Ollama
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes
from dotenv import load_dotenv
import uvicorn
import os

load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.environ['LANGSMITH_TRACING'] = 'true'
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

app = FastAPI(
    title="Langchain api server",
    version="1.0",
    description="Basic level of LLM api server with paid and free llm's"
)

add_routes(
    app,
    GoogleGenerativeAI(model="gemini-2.5-flash"),
    path="/google-gemini"
)

local_llm  = Ollama(model = "phi3:mini")

google_llm = GoogleGenerativeAI(model = "gemini-2.5-flash")

prompt1 = ChatPromptTemplate.from_template("Give me a proper roadmap for give an topic {topic}")

prompt2 = ChatPromptTemplate.from_template("Give me a today top news for topic {topic}")

prompt3 = ChatPromptTemplate.from_messages([
    ("system","You are a helpfull assistant. Please response to user quries."),
    ("user","Question: {question}")
])

add_routes(
    app,
    prompt1 | google_llm,
    path="/roadmap"
)

add_routes(
    app,
    prompt2 | local_llm,
    path="/news"
)

add_routes(
    app,
    prompt3 | google_llm,
    path="/QA"
)


if __name__=="__main__":
    uvicorn.run(app,host="localhost",port=2323)