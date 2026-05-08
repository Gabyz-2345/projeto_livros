import streamlit as st
import os 
import requests


st.set_page_config(page_title = 'Biblioteca de Livros')

API_URL =  os.getenv('API_URL')

ST.TITLE('Gestor de Livros')

with st.sidebar:
    st.header('novo livro')
    titulo = st.text_input('Digite o livro')
    autor = st.text_input('Autor')
    if st.button('Cadastrar'):
        if titulo and autor:
            res =  requests.post(API_URL, json=('titulo': titulo, 'autor' : autor))
            if res.status_code ==  200:
                st.success('Livro salvo')
            else:
                st.error('Ocorreu um erro')   

st.subheader('Livros Disponíveis')
if st.button('Livros Disponíveis'):
    try:
        livros = requests.get(API_URL).json()
        for i in livros:
            st.info(f'{i['titulo']} : {i}