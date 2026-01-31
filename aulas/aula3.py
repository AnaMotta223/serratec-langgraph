import uuid
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langgraph. checkpoint.memory import MemorySaver
from langgraph.graph import START, MessagesState, StateGraph
from dotenv import load_dotenv
import re 

load_dotenv()

 # limpar texto do modelo qwen, tirar o <think>
def clean_response(text: str) -> str: 
    # remove tags tipo <think>...</think>
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    return text.strip()

# qroq
model = ChatOpenAI(model="qwen/qwen3-32b")

# Definimos o grafo de estados para coordenarmos as mensagens
workflow = StateGraph(state_schema=MessagesState)


def call_model(state: MessagesState):  # Como chamaremos o modelo com as mensagens
    response = model.invoke(state["messages"])
    response.content = clean_response(response.content)
    return {"messages": response}

# Definindo os estados da conversa
workflow.add_edge(START, "model")
workflow.add_node("model", call_model)

# O armazenamento da memoria da conversa
memory = MemorySaver()
app = workflow.compile(checkpointer=memory)

# Definindo o ID da conversa pela tbread
thread_id = uuid.uuid4()
config = {"configurable": {"thread_id": thread_id}}

query = "Olá, eu sou o Felipe!"

input_messages = [HumanMessage(query)]
output = app.invoke({"messages": input_messages}, config)
output["messages"][-1].pretty_print()

query = "Como eu me chamo?"

input_messages = [HumanMessage(query)]
output = app.invoke({"messages": input_messages}, config)
output["messages"][-1].pretty_print()