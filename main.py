import streamlit as st
import google.generativeai as genai

#configurando api
genai.configure(api_key="AIzaSyC28NHuOZKdbVwLjLB4SmlfnGH1j8F4fio")

#modelo
modelo_AI = genai.GenerativeModel("gemini-flash-latest")

#criando a memoria
if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

#historico de mensagens
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

campo_mensagem = st.chat_input("Digite sua mensagem")

if campo_mensagem:
    #criando o user
    st.chat_message("user").write(campo_mensagem)
    mensagem = {"role" : "user", "content" : campo_mensagem }
    st.session_state["lista_mensagens"].append(mensagem)

    #resposta da IA
    resposta_IA = modelo_AI.generate_content(campo_mensagem)

    resposta_IA = resposta_IA.text

    st.chat_message("assistant").write(resposta_IA)
    mensagem_ia = {"role": "assistant", "content" : resposta_IA}
    st.session_state["lista_mensagens"].append(mensagem_ia)