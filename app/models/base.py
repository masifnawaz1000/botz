import openai
import streamlit as st
from langchain.prompts import PromptTemplate
from langchain.chat_models import ChatOpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

MODEL_NAME = "gpt-3.5-turbo"

class Llm:

    llm=ChatOpenAI()
    def __init__(self, domain, model_name=MODEL_NAME):
        self.model_name = model_name
        self.domain_prompt = domain
        
        Llm.llm = ChatOpenAI(model=model_name, openai_api_key=st.secrets["open_ai_key"])
        
        self.__prompt = PromptTemplate(
            input_variables=["chat_history", "user_input"],
            template=domain,
        )
        
        self.__memory = ConversationBufferMemory(memory_key="chat_history",return_messages=True)
        
        self.conversation_chain = ConversationChain(
            memory=self.__memory, 
            prompt=self.__prompt, 
            llm=Llm.llm,
            input_key="user_input",
            output_key="response"
        )

    @property
    def memory(self):
        return self.__memory.load_memory_variables({})


    def invoke(self, user_input):
        #final_prompt = self.__prompt.format(chat_history=self.__memory.load_memory_variables({})['chat_history'],
        #                                    user_input=user_input, domain_prompt=self.domain_prompt)
        # Print the final prompt before sending it to the LLM
        # print("Final Prompt to LLM:\n")
        # print(final_prompt)
        # print("\n" + "="*50 + "\n")
        response =""
        try:
            response = self.conversation_chain.predict(
                   user_input=user_input
            )
        except Exception as e:
            response = e

        #self.__memory.save_context({"input": "hi"}, {"output": "whats up"})
        return response
