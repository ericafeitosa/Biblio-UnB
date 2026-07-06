import streamlit as st
import pandas as pd
from src.components import page_header
from src import db

def render():
    page_header("Acervo", "Livros, artigos, teses e periódicos")

    tab_lista, tab_inserir, tab_editar, tab_excluir = st.tabs(
        ["Catálogo", "Novo item", "Editar", "Remover"]
    )

    with tab_lista:
        try:
            dados = db.get_acervo()
            if not dados:
                st.info("Acervo vazio.")
            else:
                df = pd.DataFrame(dados)
                df["disponivel"] = df["disponivel"].map({1: "Disponível", 0: "Emprestado"})
                df = df.drop(columns=["id_editora"])
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(str(e))

    with tab_inserir:
        try:
            editoras = db.get_editoras()
            if not editoras:
                st.warning("Cadastre ao menos uma editora antes de adicionar uma obra.")
            else:
                ed_map = {e["nome"]: e["id"] for e in editoras}
                with st.form("form_acervo"):
                    col1, col2 = st.columns(2)
                    with col1:
                        titulo = st.text_input("Título")
                        tipo   = st.selectbox("Tipo", ["livro","artigo","tese","periodico"], key="acv_ins_tipo")
                    with col2:
                        ano    = st.number_input("Ano", min_value=1000, max_value=2100, value=2024, step=1)
                        isbn   = st.text_input("ISBN")
                    ed_sel = st.selectbox("Editora", list(ed_map.keys()), key="acv_ins_editora")
                    submit = st.form_submit_button("Adicionar ao acervo")
                if submit:
                    if not titulo:
                        st.error("Título é obrigatório.")
                    else:
                        try:
                            db.insert_acervo(titulo, ano, tipo, isbn, ed_map[ed_sel])
                            st.success(f"**{titulo}** adicionado ao acervo.")
                            st.rerun()
                        except Exception as e:
                            st.error(str(e))
        except Exception as e:
            st.error(str(e))

    with tab_editar:
        try:
            acervo   = db.get_acervo()
            editoras = db.get_editoras()
            if not acervo:
                st.info("Nenhuma obra cadastrada.")
            elif not editoras:
                st.warning("Cadastre ao menos uma editora antes de editar uma obra.")
            else:
                ed_map   = {e["nome"]: e["id"] for e in editoras}
                ed_ids   = list(ed_map.values())
                ed_nomes = list(ed_map.keys())

                op  = {f"{a['id']} — {a['titulo']}": a for a in acervo}
                sel = st.selectbox("Obra", list(op.keys()), key="edit_acervo")
                a   = op[sel]

                tipos = ["livro","artigo","tese","periodico"]
                idx_editora_atual = ed_ids.index(a["id_editora"]) if a.get("id_editora") in ed_ids else 0

                with st.form("form_edit_acervo"):
                    col1, col2 = st.columns(2)
                    with col1:
                        tit_e  = st.text_input("Título", value=a["titulo"])
                        tipo_e = st.selectbox("Tipo", tipos, index=tipos.index(a["tipo"]), key="acv_edit_tipo")
                    with col2:
                        ano_e  = st.number_input("Ano", value=int(a["ano"] or 2024), step=1)
                        isbn_e = st.text_input("ISBN", value=a["isbn"] or "")
                    ed_e   = st.selectbox("Editora", ed_nomes, index=idx_editora_atual, key="acv_edit_editora")
                    salvar = st.form_submit_button("Salvar alterações")
                if salvar:
                    try:
                        db.update_acervo(a["id"], tit_e, ano_e, tipo_e, isbn_e, ed_map[ed_e])
                        st.success("Obra atualizada.")
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))
        except Exception as e:
            st.error(str(e))

    with tab_excluir:
        try:
            acervo = db.get_acervo()
            if not acervo:
                st.info("Nenhuma obra cadastrada.")
            else:
                st.caption("Obras com histórico de empréstimos ou reservas não podem ser removidas.")
                op  = {f"{a['id']} — {a['titulo']}": a["id"] for a in acervo}
                sel = st.selectbox("Obra", list(op.keys()), key="del_acervo")
                col1, _ = st.columns([1, 3])
                with col1:
                    if st.button("Remover do acervo"):
                        try:
                            db.delete_acervo(op[sel])
                            st.success("Obra removida.")
                            st.rerun()
                        except ValueError as e:
                            st.error(str(e))
        except Exception as e:
            st.error(str(e))