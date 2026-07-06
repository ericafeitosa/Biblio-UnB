import streamlit as st
import pandas as pd
from src.components import page_header
from src import db

def render():
    page_header("Empréstimos", "Controle de retiradas e devoluções")

    tab_ativos, tab_todos, tab_inserir, tab_devolver, tab_excluir = st.tabs(
        ["Em aberto", "Histórico", "Novo empréstimo", "Devolver", "Excluir"]
    )

    with tab_ativos:
        try:
            df = pd.DataFrame(db.get_emprestimos_ativos())
            if df.empty:
                st.info("Nenhum empréstimo em aberto.")
            else:
                df["dias_atraso"] = df["dias_atraso"].apply(
                    lambda x: f"{x} dias de atraso" if (x or 0) > 0 else "Em dia"
                )
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(str(e))

    with tab_todos:
        try:
            df = pd.DataFrame(db.get_todos_emprestimos())
            if df.empty:
                st.info("Nenhum empréstimo registrado ainda.")
            else:
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(str(e))

    with tab_inserir:
        try:
            usuarios    = db.get_usuarios()
            disponiveis = db.get_acervo_disponiveis()
            if not usuarios:
                st.warning("Cadastre ao menos um usuário antes de registrar empréstimos.")
            elif not disponiveis:
                st.warning("Não há obras disponíveis no momento.")
            else:
                st.caption("Prazo padrão: 14 dias. A trigger conclui automaticamente reservas ativas.")
                usr_map = {f"{u['id']} — {u['nome']}": u["id"] for u in usuarios}
                acv_map = {f"{a['id']} — {a['titulo']}": a["id"] for a in disponiveis}
                with st.form("form_emp"):
                    col1, col2 = st.columns(2)
                    with col1:
                        usr_sel = st.selectbox("Usuário", list(usr_map.keys()))
                    with col2:
                        acv_sel = st.selectbox("Obra disponível", list(acv_map.keys()))
                    submit = st.form_submit_button("Registrar empréstimo")
                if submit:
                    try:
                        db.insert_emprestimo(usr_map[usr_sel], acv_map[acv_sel])
                        st.success("Empréstimo registrado. Devolução prevista em 14 dias.")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))
        except Exception as e:
            st.error(str(e))

    with tab_devolver:
        try:
            ativos = db.get_emprestimos_ativos()
            if not ativos:
                st.info("Nenhum empréstimo em aberto para devolução.")
            else:
                st.caption("Se houver atraso, a multa de R$ 0,90/dia é calculada automaticamente.")
                op  = {f"#{a['emprestimo_id']} — {a['usuario']} · {a['obra']}": a["emprestimo_id"]
                       for a in ativos}
                sel = st.selectbox("Empréstimo", list(op.keys()), key="emp_dev_sel")
                col1, _ = st.columns([1,3])
                with col1:
                    if st.button("Confirmar devolução"):
                        try:
                            db.devolver_livro(op[sel])
                            st.success("Devolução registrada. Verifique a aba Multas se houver atraso.")
                            st.rerun()
                        except Exception as e:
                            st.error(str(e))
        except Exception as e:
            st.error(str(e))

    with tab_excluir:
        try:
            todos = db.get_todos_emprestimos()
            if not todos:
                st.info("Nenhum empréstimo encontrado.")
            else:
                st.caption("Excluir um empréstimo também remove a multa associada a ele, se houver.")
                op  = {f"#{e['id']} — {e['usuario']} · {e['obra']} [{e['status']}]": e["id"]
                       for e in todos}
                sel = st.selectbox("Empréstimo", list(op.keys()), key="del_emp")
                col1, _ = st.columns([1,3])
                with col1:
                    if st.button("Excluir registro"):
                        try:
                            db.delete_emprestimo(op[sel])
                            st.success("Registro excluído.")
                            st.rerun()
                        except Exception as e:
                            st.error(str(e))
        except Exception as e:
            st.error(str(e))