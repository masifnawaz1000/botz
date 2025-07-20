import streamlit as st
from langgraph import LangGraph
from langchain.chat_models import ChatOpenAI
from app.models.base import  Llm


class Graph:

    def __init__(self):
        self.user_preferences = {}
        self.generated_outfits = []
        self.refined_outfits = []

    # Define a function to process user queries
    def process_query(query):
        pass
    def compile_graph(self):
        # Add the function to LangGraph
        lg = LangGraph()
        lg.add_node("process_query", self.process_query)

        # Define the chain of thought
        lg.add_edge("start", "process_query")
        lg.add_edge("process_query", "end")
        return lg.compile()