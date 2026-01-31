from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import re


load_dotenv()

model = init_chat_model(
    "qwen/qwen3-32b",
    model_provider="openai"
)

# limpar texto do modelo qwen, tirar o <think>
def clean_response(text: str) -> str:
    # remove blocos ``` ```
    # text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

    # remove tags tipo <think>...</think>
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)

    return text.strip()

# metodo inicio aula

# messages = [
#     SystemMessage(content="Traduza o seguinte texto para português"),
#     HumanMessage(content="Hi!")
# ]

# response = model.invoke(messages)
# print(response.content)

# Limpar o texto no modelo qwen
# raw = response.content
# clean = clean_response(raw)

# print(clean)


# metodo final da aula

system_template = "Traduzir o seguinte texto para {idioma}"

prompt_template = ChatPromptTemplate.from_messages(
    [("system", system_template), ("user", "{text}")]
)

prompt = prompt_template.invoke({"idioma": "português", "text": "Hi!"})
response = model.invoke(prompt)

# print(response.content)

raw = response.content
clean = clean_response(raw)

print(clean)