import streamlit as st
import pandas as pd
from src.components import page_header, section
from src import db

def render():
    page_header("Autores", "Cadastro de autores do acervo")
    tab_l, tab_i = st.tabs(["Listagem", "Novo autor"])

    with tab_l:
        try:
            autores = db.get_autores()
            if not autores:
                st.info("Nenhum autor cadastrado.")
            else:
                st.dataframe(pd.DataFrame(autores), use_container_width=True, hide_index=True)
                section("Excluir autor")
                op  = {f"{a['id']} — {a['nome']}": a["id"] for a in autores}
                sel = st.selectbox("Autor", list(op.keys()))
                col1, _ = st.columns([1,3])
                with col1:
                    if st.button("Excluir autor"):
                        db.delete_autor(op[sel])
                        st.success("Autor excluído.")
                        st.rerun()
        except Exception as e:
            st.error(str(e))

    with tab_i:
        with st.form("form_autor"):
            nome      = st.text_input("Nome completo")
            data_nasc = st.date_input("Data de nascimento", value=None)
            submit    = st.form_submit_button("Cadastrar autor")
        if submit:
            if not nome:
                st.error("Nome é obrigatório.")
            else:
                try:
                    db.insert_autor(nome, str(data_nasc) if data_nasc else None)
                    st.success(f"Autor **{nome}** cadastrado.")
                    st.rerun()
                except Exception as e:
                    st.error(str(e))