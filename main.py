import os
from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate

api_key = 'API DA GROQ'

os.environ['GROQ_API_KEY'] = api_key

chat = ChatGroq(model='llama-3.3-70b-versatile')

def modelo_legenda (mensagens):
    mensagens_modelo = [('system', 'Você é um assistente que gera  SOMENTE 3 legendas e 5 #, para uma foto de instagram com as caracteristicas que o usuario passar')]
    mensagens_modelo += mensagens
    template = ChatPromptTemplate.from_messages(mensagens_modelo)
    chain = template | chat
    return chain.invoke({}).content




print("Bem_vindo ao MeloLegendas\n")

mensagens = []

while True:
    descricao = input('caracter foto:')
    if descricao.lower() == 'x':
        break
   
    mensagens.append(('user', descricao))
    resposta = modelo_legenda(mensagens)
    mensagens.append(('assistant', resposta))
    print(f"\nModelo: {resposta}\n")

print('obrigado por usar o Gerador de Legenda')
print(mensagens)