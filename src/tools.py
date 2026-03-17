import os
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_ollama import ChatOllama
from utilities import validate_float
@tool
def search_web(query: str) -> str:
    """Search the internet for the current news or general stock price of a specific company."""
    search = DuckDuckGoSearchRun()
    try:
        return search.invoke(query)
    except Exception as e:
        return f"Search failed with error: {str(e)}"


@tool
def calculate_difference(current_price: float, target_price: float) -> str:
    """
    Subtract the current price found on the web from the internal target price.
    difference = target_price - current_price
    """

    try:
        current_price = validate_float(current_price, "Current price")
        target_price = validate_float(target_price, "Target price")
        difference = target_price - current_price
        return str(difference)

    except Exception as e:
        return f"Calculation error: {str(e)}"

@tool
def write_report(filename: str, content: str) -> str:
    """
    Save a text file into the data/ folder containing the final buy/sell recommendation.
    """
    try:
        data_dir = os.path.join(os.getcwd(), "data")
        os.makedirs(data_dir, exist_ok=True)
        filepath = os.path.join(data_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return f"Report successfully saved to {filepath}"

    except Exception as e:
        return f"Failed to write report: {str(e)}"
    


