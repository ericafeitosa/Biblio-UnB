import streamlit as st
import pandas as pd
from src.components import page_header, section
from src import db

def render():
    page_header("Dashboard", "Visão geral do acervo e movimentações")

    try:
        dados = db.get_dashboard()
        cols = st.columns(4, gap="medium")
        for col, (label, valor) in zip(cols, dados.items()):
            col.metric(label, valor)
    except Exception as e:
        st.error(f"Erro de conexão: {e}")
        st.info("Configure DB_HOST, DB_USER, DB_PASS e DB_NAME no arquivo .env")
        return

    st.markdown("---")
    section("Empréstimos em aberto")
    try:
        df = pd.DataFrame(db.get_emprestimos_ativos())
        if df.empty:
            st.info("Nenhum empréstimo ativo no momento.")
        else:
            st.dataframe(df, use_container_width=True, hide_index=True)
    except Exception as e:
        st.error(str(e))