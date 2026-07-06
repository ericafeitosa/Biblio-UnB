import streamlit as st
import pandas as pd
from src.components import page_header
from src import db

def render():
    page_header("Reservas", "Fila de espera para obras indisponíveis")

    tab_ativas, tab_todas, tab_inserir, tab_cancelar = st.tabs(
        ["Ativas", "Histórico", "Nova reserva", "Cancelar"]
    )

    with tab_ativas:
        try:
            df = pd.DataFrame(db.get_reservas_ativas())
            if df.empty:
                st.info("Nenhuma reserva ativa.")
            else:
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(str(e))

    with tab_todas:
        try:
            df = pd.DataFrame(db.get_todas_reservas())
            if df.empty:
                st.info("Nenhuma reserva registrada ainda.")
            else:
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(str(e))

    with tab_inserir:
        try:
            usuarios = db.get_usuarios()
            acervo   = db.get_acervo()
            if not usuarios or not acervo:
                st.warning("Cadastre usuários e obras antes de criar reservas.")
            else:
                usr_map = {f"{u['id']} — {u['nome']}": u["id"] for u in usuarios}
                acv_map = {f"{a['id']} — {a['titulo']}": a["id"] for a in acervo}
                with st.form("form_reserva"):
                    col1, col2 = st.columns(2)
                    with col1:
                        usr_sel = st.selectbox("Usuário", list(usr_map.keys()))
                    with col2:
                        acv_sel = st.selectbox("Obra", list(acv_map.keys()))
                    submit = st.form_submit_button("Criar reserva")
                if submit:
                    try:
                        db.insert_reserva(usr_map[usr_sel], acv_map[acv_sel])
                        st.success("Reserva criada com sucesso.")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))
        except Exception as e:
            st.error(str(e))

    with tab_cancelar:
        try:
            ativas = db.get_reservas_ativas()
            if not ativas:
                st.info("Nenhuma reserva ativa para cancelar.")
            else:
                op  = {f"#{r['id']} — {r['usuario']} · {r['obra']}": r["id"] for r in ativas}
                sel = st.selectbox("Reserva", list(op.keys()))
                col1, _ = st.columns([1,3])
                with col1:
                    if st.button("Cancelar reserva"):
                        try:
                            db.cancelar_reserva(op[sel])
                            st.success("Reserva cancelada.")
                            st.rerun()
                        except Exception as e:
                            st.error(str(e))
        except Exception as e:
            st.error(str(e))