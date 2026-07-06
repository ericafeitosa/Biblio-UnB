import streamlit as st
import pandas as pd
from src.components import page_header, section
from src import db

def render():
    page_header("Editoras", "Editoras responsáveis pelas publicações")
    tab_l, tab_i = st.tabs(["Listagem", "Nova editora"])

    with tab_l:
        try:
            eds = db.get_editoras()
            if not eds:
                st.info("Nenhuma editora cadastrada.")
            else:
                st.dataframe(pd.DataFrame(eds), use_container_width=True, hide_index=True)
                section("Excluir editora")
                op  = {f"{e['id']} — {e['nome']}": e["id"] for e in eds}
                sel = st.selectbox("Editora", list(op.keys()))
                col1, _ = st.columns([1,3])
                with col1:
                    if st.button("Excluir editora"):
                        db.delete_editora(op[sel])
                        st.success("Editora excluída.")
                        st.rerun()
        except Exception as e:
            st.error(str(e))

    with tab_i:
        with st.form("form_ed"):
            col1, col2 = st.columns(2)
            with col1:
                nome   = st.text_input("Nome")
                cidade = st.text_input("Cidade")
            with col2:
                pais = st.text_input("País", value="Brasil")
            submit = st.form_submit_button("Cadastrar editora")
        if submit:
            if not nome:
                st.error("Nome é obrigatório.")
            else:
                try:
                    db.insert_editora(nome, cidade, pais)
                    st.success(f"Editora **{nome}** cadastrada.")
                    st.rerun()
                except Exception as e:
                    st.error(str(e))