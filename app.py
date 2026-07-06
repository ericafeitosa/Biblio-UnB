import streamlit as st
from src.style import CSS
from src.pages import (
    dashboard, usuarios, acervo, autores,
    categorias, editoras, emprestimos,
    reservas, multas, relatorios
)

st.set_page_config(page_title="BiblioUnb+", layout="wide", page_icon=None)

st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

PAGINAS = {
    "Dashboard": dashboard.render,
    "Usuários": usuarios.render,
    "Acervo": acervo.render,
    "Autores": autores.render, 
    "Categorias": categorias.render,
    "Editoras": editoras.render,
    "Empréstimos": emprestimos.render,
    "Reservas": reservas.render,
    "Multas": multas.render,
    "Relatórios": relatorios.render,
}

st.sidebar.markdown('<div class="logo">BiblioUnB+</div>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="logo-sub">Biblioteca Acadêmica</div>', unsafe_allow_html=True)
pagina_selecionada = st.sidebar.selectbox("Navegação", list(PAGINAS.keys()), label_visibility="visible")


PAGINAS[pagina_selecionada]()