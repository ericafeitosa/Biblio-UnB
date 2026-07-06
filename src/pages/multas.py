import streamlit as st
import pandas as pd
from src.components import page_header
from src import db

def render():
    page_header("Multas", "Controle de penalidades por atraso")

    tab_pend, tab_todas, tab_pagar = st.tabs(["Pendentes", "Histórico", "Registrar pagamento"])

    with tab_pend:
        try:
            df = pd.DataFrame(db.get_multas_pendentes())
            if df.empty:
                st.info("Nenhuma multa pendente.")
            else:
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(str(e))

    with tab_todas:
        try:
            df = pd.DataFrame(db.get_todas_multas())
            if df.empty:
                st.info("Nenhuma multa registrada ainda.")
            else:
                st.dataframe(df, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(str(e))

    with tab_pagar:
        try:
            pendentes = db.get_multas_pendentes()
            if not pendentes:
                st.info("Não há multas pendentes de pagamento.")
            else:
                op = {f"#{m['multa_id']} — {m['usuario']} · {m['obra']} · R$ {m['valor']:.2f}": m["multa_id"]
                      for m in pendentes}
                sel = st.selectbox("Multa", list(op.keys()))
                col1, _ = st.columns([1,3])
                with col1:
                    if st.button("Confirmar pagamento"):
                        try:
                            db.pagar_multa(op[sel])
                            st.success("Pagamento registrado.")
                            st.rerun()
                        except Exception as e:
                            st.error(str(e))
        except Exception as e:
            st.error(str(e))