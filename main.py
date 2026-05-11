from typing import TypedDict, List
from langgraph.graph import StateGraph

class ChatState(TypedDict):
    messages: List[str]

def user_input_node(state: ChatState) -> ChatState:
    user_message = input("You: ")
    state["messages"].append(f"User: {user_message}")
    return state

def agent_response_node(state: ChatState) -> ChatState:
    last_message = state["messages"][-1]
    reply = f"I see you said, '{last_message.split(': ')[1]}'"
    state["messages"].append(f"Agent: {reply}")
    return state

graph = StateGraph(ChatState)
graph.add_node("input", user_input_node)
graph.add_node("respond", agent_response_node)

graph.add_edge("input", "respond")
graph.set_entry_point("input")

app = graph.compile()
state = {"messages": []}

for _ in range(2):
    state = app.invoke(state)
    print(state)