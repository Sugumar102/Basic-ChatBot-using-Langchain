import requests
import streamlit as st


def get_google_roadmap(input_text):
    response = requests.post("http://localhost:2323/roadmap/invoke",
                             json={'input':{"topic":input_text}})
    return response.json()['output']

def get_ollama_news(input_text):
    response = requests.post("http://localhost:2323/news/invoke",
                             json={'input':{"topic":input_text}})
    return response.json()['output']

def get_google_QA(input_text):
    response = requests.post("http://localhost:2323/QA/invoke",
                             json={'input':{"question":input_text}})
    return response.json()['output']


st.title("Langchain demo with LLM API's")

input_text_1 = st.text_input("Write a roadmap topic")
input_text_2 = st.text_input("wrtie a topic for news")
input_text_3 = st.text_input("ask you questions here")

if input_text_1:
    st.write(get_google_roadmap(input_text_1))

if input_text_2:
    st.write(get_ollama_news(input_text_2))

if input_text_3:
    st.write(get_google_QA(input_text_3))