import streamlit as st

def page_header(titulo: str, subtitulo: str = ""):
    st.markdown(f"<h1>{titulo}</h1>", unsafe_allow_html=True)
    if subtitulo:
        st.markdown(f"<p style='color:var(--ink-soft);font-size:0.9rem;margin-top:-0.5rem;margin-bottom:0'>{subtitulo}</p>",
                    unsafe_allow_html=True)
    st.markdown('<hr class="page-rule">', unsafe_allow_html=True)

def section(label: str):
    st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)