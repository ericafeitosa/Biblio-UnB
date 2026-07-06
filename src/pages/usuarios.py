import streamlit as st
import pandas as pd
from PIL import Image
import io
from src.components import page_header, section
from src import db

def render():
    page_header("Usuários", "Cadastro de alunos e professores")

    tab_lista, tab_inserir, tab_editar, tab_foto = st.tabs(
        ["Cadastros", "Novo usuário", "Editar", "Foto"]
    )

    with tab_lista:
        try:
            usuarios = db.get_usuarios()
            if not usuarios:
                st.info("Nenhum usuário cadastrado ainda.")
            else:
                st.dataframe(pd.DataFrame(usuarios), use_container_width=True, hide_index=True)

                section("Excluir cadastro")
                st.caption("A exclusão é bloqueada se o usuário tiver histórico de empréstimos ou reservas.")
                opcoes = {f"{u['id']} — {u['nome']}": u["id"] for u in usuarios}
                sel = st.selectbox("Usuário", list(opcoes.keys()), key="del_usr")
                col1, col2 = st.columns([1, 3])
                with col1:
                    if st.button("Excluir usuário", key="btn_del_usr"):
                        try:
                            db.delete_usuario(opcoes[sel])
                            st.success("Usuário excluído com sucesso.")
                            st.rerun()
                        except ValueError as e:
                            st.error(str(e))
        except Exception as e:
            st.error(str(e))

    with tab_inserir:
        with st.form("form_inserir_usuario"):
            col1, col2 = st.columns(2)
            with col1:
                nome  = st.text_input("Nome completo")
                email = st.text_input("E-mail institucional")
            with col2:
                telefone = st.text_input("Telefone")
                tipo     = st.selectbox("Vínculo", ["aluno", "professor"], key="usr_ins_tipo")
            foto_up = st.file_uploader("Foto de perfil (opcional)", type=["jpg","jpeg","png"])
            submit  = st.form_submit_button("Cadastrar usuário")

        if submit:
            if not nome or not email:
                st.error("Nome e e-mail são obrigatórios.")
            else:
                try:
                    db.insert_usuario(nome, email, telefone, tipo,
                                      foto_up.read() if foto_up else None)
                    st.success(f"Usuário **{nome}** cadastrado.")
                    st.rerun()
                except Exception as e:
                    st.error(str(e))

    with tab_editar:
        try:
            usuarios = db.get_usuarios()
            if not usuarios:
                st.info("Nenhum usuário para editar.")
            else:
                opcoes = {f"{u['id']} — {u['nome']}": u for u in usuarios}
                sel_key = st.selectbox("Selecione o usuário", list(opcoes.keys()), key="edit_usr_sel")
                u = opcoes[sel_key]
                with st.form("form_editar_usuario"):
                    col1, col2 = st.columns(2)
                    with col1:
                        nome_e  = st.text_input("Nome",    value=u["nome"])
                        email_e = st.text_input("E-mail",  value=u["email"])
                    with col2:
                        tel_e  = st.text_input("Telefone", value=u["telefone"] or "")
                        tipo_e = st.selectbox("Vínculo", ["aluno","professor"],
                                              index=0 if u["tipo"]=="aluno" else 1,
                                              key="usr_edit_tipo")
                    salvar = st.form_submit_button("Salvar alterações")
                if salvar:
                    try:
                        db.update_usuario(u["id"], nome_e, email_e, tel_e, tipo_e)
                        st.success("Dados atualizados.")
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))
        except Exception as e:
            st.error(str(e))

    with tab_foto:
        try:
            usuarios = db.get_usuarios()
            if not usuarios:
                st.info("Nenhum usuário cadastrado.")
            else:
                opcoes = {f"{u['id']} — {u['nome']}": u["id"] for u in usuarios}
                sel = st.selectbox("Usuário", list(opcoes.keys()), key="foto_usr")
                col1, col2 = st.columns([1,3])
                with col1:
                    if st.button("Carregar foto"):
                        foto = db.get_foto_usuario(opcoes[sel])
                        if foto:
                            img = Image.open(io.BytesIO(foto))
                            st.image(img, width=260)
                        else:
                            st.info("Sem foto cadastrada para este usuário.")
        except Exception as e:
            st.error(str(e))