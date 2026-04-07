import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools import search_flights, search_hotels, calculate_budget

# Load environment variables
load_dotenv()

def create_travel_agent():
    """
    Creates a professional Travel Assistant using the standard LangChain 
    Agent factory (StateGraph based) as per the project requirements.
    """
    # 1. Load system prompt from file
    prompt_path = os.path.join(os.path.dirname(__file__), "system_prompt.txt")
    with open(prompt_path, "r", encoding="utf-8") as f:
        system_content = f.read()

    # 2. Define tools
    tools = [search_flights, search_hotels, calculate_budget]

    # 3. Initialize the model 
    # (The environment's factory prefers a model instance or string)
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    # 4. Create the agent using the standard factory from the venv
    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=system_content,
        debug=True # Enable detailed logging for debugging
    )

    return agent

if __name__ == "__main__":
    # Test run from terminal
    from langchain_core.messages import HumanMessage
    agent = create_travel_agent()
    # Invoke the graph with initial message
    response = agent.invoke({"messages": [HumanMessage(content="Chào bạn, mình muốn đi Đà Nẵng.")]})
    print(f"Agent response: {response['messages'][-1].content}")
