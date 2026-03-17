# --- src/agent.py ---

# ChatOllama: The bridge that connects LangChain to your locally running Ollama server.
from langchain_ollama import ChatOllama

# ChatPromptTemplate: A tool to structure the conversation between the human and the AI system.
from langchain_core.prompts import ChatPromptTemplate

# create_tool_calling_agent: The factory function that binds an LLM to specific tools.
# AgentExecutor: The runtime engine that manages the 'loop' (Thought -> Action -> Observation).
from langchain.agents import create_tool_calling_agent, AgentExecutor

# Importing the custom logic you built in other modules.
from src.tools import calculate_difference, search_web, calculate, summarize_text, write_report, write_to_file
from src.memory import retrieve_internal_docs

def build_agent():

    llm = ChatOllama(model="llama3.1", temperature=0) 
    tools = [search_web, calculate_difference, write_report, retrieve_internal_docs]
    
    system_prompt = (
        "You are an expert financial analyst with access to the following tools: "
        "1. search_web(query) - to find current news and stock prices. "
        "2. calculate_difference(current_price, target_price) - to compute the difference between two prices. "
        "3. write_report(filename, content) - to save a report to a text file. "
        "4. retrieve_internal_docs(query) - to search internal company documents for relevant information. "
        "Use these tools to answer the user's query step by step, and provide a final summary report."
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    
    agent = create_tool_calling_agent(llm, tools, prompt)
    return AgentExecutor(agent=agent, 
                         tools=tools, 
                         verbose=True,
                         handle_parsing_errors=True)