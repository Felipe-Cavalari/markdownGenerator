import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from utils.tokenCalculator import calc_cost_by_1m_tokens

load_dotenv(dotenv_path="./config/.env")
openAIKey = os.getenv("openaiKey")

client = OpenAI(api_key=openAIKey)

prompt = input("Digite o tema que deseja gerar o arquivo markdown: \n")

print("Iniciando sua resposta")

response = client.responses.create(
    model="gpt-5",
    input=prompt,
    instructions="Sempre gerar a resposta em markdown"

)

# Converte o response em um Json
response_dict = response.model_dump()

# coletando dados
responseId = response_dict["id"]
model = response_dict["model"]



# Tenta salvar o arquivo da resposta
try:
    os.makedirs("./responses", exist_ok=True)
    with open(f"./responses/response_{responseId}.json", "w", encoding="utf-8") as f:
        json.dump(response.model_dump(), f, indent=2, ensure_ascii=False)
    print("Arquivo salvo com sucesso! \n")
except Exception as e:
    print(f" Deu erro nisso aqui: {e}")

# Salva o output em um text
try:
    os.makedirs("./markdowns", exist_ok=True)
    with open(f"./markdowns/response_{responseId}.md", "w", encoding="utf-8") as f:
        f.write(response.output_text)
    print("Arquivo salvo com sucesso! \n")
except Exception as e:
    print(f" Deu erro ao salvar o markdown {e}")

promptTokens = response_dict["usage"]["input_tokens"]
completionTokens = response_dict["usage"]["output_tokens"]

try:
    costs = calc_cost_by_1m_tokens(model, promptTokens, completionTokens)
    print(f"Retorno dos calculos: {costs}")
except Exception as e:
    print(f"Não deu certo o cálculo {e} \n")



print(f"""Resposta do prompt:
      
{response.output_text}""")

print(f""""Uso de tokens e precificação estimulada dessa chamada:
      
Tokens de input: {promptTokens}
Tokens de output: {completionTokens}

Custo estimado: R${costs:.6f}""")
