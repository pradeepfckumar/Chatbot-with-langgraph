from langgraph.graph import Stategraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI()

class ChatState(TypedDict):
    messages:  Annotated[list[BaseMessage], add_messages]

def chat_nodes(state: ChatState):
    messages = state['messages']
    response = llm.invoke(messages)
    return {'messages':[response]}

checkpointer = InMemorySaver()
graph = Stategraph(ChatState)
graph.add_node("chat_node", chat_nodes)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node",END)

chatbot = graph.compile(checkpointer=checkpointer)

