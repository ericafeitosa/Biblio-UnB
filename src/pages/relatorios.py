import streamlit as st
import pandas as pd
from src.components import page_header, section
from src import db

def render():
    page_header("Relatórios", "Consultas via views do banco de dados")

    section("vw_emprestimos_ativos — empréstimos não devolvidos com dias de atraso")
    try:
        df = pd.DataFrame(db.get_emprestimos_ativos())
        if df.empty:
            st.info("Nenhum empréstimo ativo.")
        else:
            st.dataframe(df, use_container_width=True, hide_index=True)
    except Exception as e:
        st.error(str(e))

    st.markdown("---")

    section("vw_multas_pendentes — multas não pagas com dados do usuário e obra")
    try:
        df = pd.DataFrame(db.get_multas_pendentes())
        if df.empty:
            st.info("Nenhuma multa pendente.")
        else:
            st.dataframe(df, use_container_width=True, hide_index=True)
    except Exception as e:
        st.error(str(e))

    st.markdown("---")
    st.caption(
        "Utilizamos o Claude (Anthropic) para auxiliar na geração do código "
        "Streamlit e revisão da lógica SQL."
    )