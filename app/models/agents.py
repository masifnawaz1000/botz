import sqlite3

import pandas as pd
from langchain.agents import initialize_agent, AgentType, Tool
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate


class Agent:

    def __init__(self):


    # Tool functions (SQL execution, data analysis, plot generation)
    def execute_sql_query(self, sql_query):
        connection = sqlite3.connect('your_database.db')  # Change database path
        df = pd.read_sql_query(sql_query, connection)
        connection.close()
        return df

    def analyze_data_with_llm(self, dataframe):
        data_summary = dataframe.describe().to_string()
        return data_summary

    def generate_dynamic_plot(dataframe, plot_type, x_col=None, y_col=None):
        plt.figure(figsize=(10, 6))
        if plot_type == 'bar':
            dataframe.plot(kind='bar', x=x_col, y=y_col, color='skyblue', legend=False)
            plt.title(f'Bar Plot: {y_col} vs {x_col}')
        elif plot_type == 'line':
            dataframe.plot(kind='line', x=x_col, y=y_col, marker='o')
            plt.title(f'Line Plot: {y_col} vs {x_col}')
        elif plot_type == 'scatter':
            plt.scatter(dataframe[x_col], dataframe[y_col], color='red')
            plt.title(f'Scatter Plot: {y_col} vs {x_col}')
        elif plot_type == 'pie':
            dataframe.groupby(y_col).size().plot(kind='pie', autopct='%1.1f%%', legend=False)
            plt.title(f'Pie Chart: Distribution of {y_col}')
        else:
            raise ValueError(f"Unsupported plot type: {plot_type}")

        # Save the plot
        plot_filename = f"generated_{plot_type}_plot.png"
        plt.tight_layout()
        plt.savefig(plot_filename)
        plt.close()  # Close the plot to free memory
        return plot_filename

    # Initialize the LLM (use a specific LLM like OpenAI's GPT-3 or GPT-4)
    llm = ChatOpenAI(temperature=0.7)

    # Agent prompt template including tool names and descriptions
    def invoke_agent(self):
        TOOLS = [
            Tool(name="execute_sql_query", func=execute_sql_query, description="Execute SQL query on the database."),
            Tool(name="analyze_data_with_llm", func=analyze_data_with_llm,
                 description="Analyze the data and generate insights."),
            Tool(name="generate_dynamic_plot", func=generate_dynamic_plot,
                 description="Generate various plots (bar, line, scatter, pie) from the data.")
        ]
        # Initialize the agent with the tools and LLM
        prompt = PromptTemplate(input_variables=["user_request"], template=agent_prompt_template)
        agent = initialize_agent(tools=tools, agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION, llm=llm, verbose=True)

        # Function to handle user request
        def handle_user_request(user_request):
            # Let the agent process the user request and decide the actions and tools
            response = agent.run(user_request)
            return response

        # Example user request
        user_request = "Show me the total sales by category for the last quarter"
        response = handle_user_request(user_request)
        print(response)
