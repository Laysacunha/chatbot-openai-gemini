# titulo
# input do chat
# a cada mensagem enviada:
    # mostrar a mensagem que o usuario enviou no chat
    # enviar essa mensagem para a IA responder
    # aparece na tela a resposta da IA

# streamlit - frontend e backend

import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

#carrega as variáveis do arquivo .env para o ambiente do Python
load_dotenv()

#recupera a chave da API do Gemini do ambiente
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("A chave da API do Gemini não foi encontrada. Por favor, verifique o arquivo .env.")
    st.stop()

genai.configure(api_key=api_key)
modelo = genai.GenerativeModel("gemini-2.5-flash")

#habilite essas linhas de código caso gemini-2.5-flash não esteja disponível para você, 
# ou caso queira testar outro modelo. Elas listam os modelos disponíveis para a sua conta 
# e criam um modelo personalizado com instruções específicas.
#try:
#    print("Modelos disponíveis para você:")
#    for m in genai.list_models():
#        if 'generateContent' in m.supported_generation_methods:
#            print(f"- {m.name}")
#except Exception as e:
#    print(f"Erro ao listar modelos: {e}")

#segunda opção de criação de modelo para que ele tenha personalidde
#modelo = genai.GenerativeModel(
#   model_name="gemini-pro", 
#   system_instructions="Você é um tutor de programação sarcástico que responde em português")

#st.write("### ChatBot com IA") # markdown ou a opção abaixo:
st.title("🤖 ChatBot com Gemini")

# session_state = memoria do streamlit
if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

# exibir o histórico de mensagens
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["parts"]
    st.chat_message(role).write(content)

mensagem_usuario = st.chat_input("Escreva sua mensagem aqui")

if mensagem_usuario:
    # user -> ser humano
    # assistant -> inteligencia artificial
    st.chat_message("user").write(mensagem_usuario)
    mensagem = {"role": "user", "parts": mensagem_usuario}
    st.session_state["lista_mensagens"].append(mensagem)

    # resposta da IA
    resposta_modelo = modelo.generate_content(
      st.session_state["lista_mensagens"],
    )
    
    resposta_ia = resposta_modelo.text

    # exibir a resposta da IA na tela
    st.chat_message("model").write(resposta_ia)
    mensagem_ia = {"role": "model", "parts": resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)


