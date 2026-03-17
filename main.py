import os
from src.agent import build_agent


if not os.path.exists("data"):
    os.makedirs("data")

def main():
    print("--- Starting Agent Lab ---")
    agent_executor = build_agent()
    
    query = (
        "Find the current news and price for Microsoft. Then check our internal strategy docs for our target price. Calculate the difference, and write a summary report to 'data/msft_report.txt'."
         )
    
    result = agent_executor.invoke({"input": query})
    print("\nFINAL OUTPUT:\n", result["output"])

if __name__ == "__main__":
    main()