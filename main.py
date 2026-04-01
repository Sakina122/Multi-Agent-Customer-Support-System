# main.py
from agents.policy_agent import policy_agent

def handle_query(query: str):
    response = policy_agent(query)

    return {
        "response": response,
        "agent": "Customer Support Assistant"
    }