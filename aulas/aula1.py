import os 
from dotenv import load_dotenv
from openai import OpenAI
import re

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# def clean_response(text: str) -> str:
#     """
#     Remove o raciocínio interno (<think>) da resposta do modelo.
#     """
#     # remove tudo entre <think>...</think>
#     text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
#     return text.strip()


# raw = response.content
# clean = clean_response(raw)


print("iniciando o client Openai...")
client = OpenAI(
    base_url=os.getenv("OPENAI_API_BASE"),
    api_key=api_key
) 

print("Client Openai iniciado com sucesso.")
completion = client.chat.completions.create(
    model="qwen/qwen3-32b",
        messages=[
            {"role": "system", "content": "Você é um expert sobre a história dos LLMs."},
            {
                "role": "user", 
                "content": "em um parágrafo, conte uma história o promeiro LLM."
            }
    ],
    temperature=0.1
)

print(completion.choices[0].message.content)