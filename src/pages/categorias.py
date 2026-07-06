import streamlit as st
import pandas as pd
from src.components import page_header, section
from src import db

def render():
    page_header("Categorias", "Classificação temática do acervo")
    tab_l, tab_i = st.tabs(["Listagem", "Nova categoria"])

    with tab_l:
        try:
            cats = db.get_categorias()
            if not cats:
                st.info("Nenhuma categoria cadastrada.")
            else:
                st.dataframe(pd.DataFrame(cats), use_container_width=True, hide_index=True)
                section("Excluir categoria")
                op  = {f"{c['id']} — {c['nome']}": c["id"] for c in cats}
                sel = st.selectbox("Categoria", list(op.keys()))
                col1, _ = st.columns([1,3])
                with col1:
                    if st.button("Excluir categoria"):
                        db.delete_categoria(op[sel])
                        st.success("Categoria excluída.")
                        st.rerun()
        except Exception as e:
            st.error(str(e))

    with tab_i:
        with st.form("form_cat"):
            nome   = st.text_input("Nome da categoria")
            submit = st.form_submit_button("Cadastrar categoria")
        if submit:
            if not nome:
                st.error("Nome é obrigatório.")
            else:
                try:
                    db.insert_categoria(nome)
                    st.success(f"Categoria **{nome}** cadastrada.")
                    st.rerun()
                except Exception as e:
                    st.error(str(e))