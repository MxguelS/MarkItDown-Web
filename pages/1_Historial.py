import os
import streamlit as st

st.set_page_config(
    page_title="Historial — MarkItDown Web",
    page_icon="📋",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&display=swap');

.block-container { max-width: 800px !important; padding-top: 2.5rem !important; }

h1 {
    font-family: 'JetBrains Mono', monospace !important;
    color: #d4a017 !important;
    font-size: 2rem !important;
    letter-spacing: -0.03em;
}

[data-testid="stDownloadButton"] button {
    background: #d4a017 !important;
    color: #0d1117 !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 6px !important;
    transition: all 0.15s ease;
}
[data-testid="stDownloadButton"] button:hover {
    background: #f0b824 !important;
    box-shadow: 0 4px 14px rgba(212, 160, 23, 0.35) !important;
    transform: translateY(-1px);
}

[data-testid="stExpander"] {
    border: 1px solid #2a2d3e !important;
    border-radius: 8px !important;
}
</style>
""", unsafe_allow_html=True)

st.title("Historial")

historial = st.session_state.get("historial", [])

if not historial:
    st.info("Sin conversiones en esta sesión.")
else:
    if st.button("🗑️ Limpiar historial"):
        st.session_state["historial"] = []
        st.rerun()

    for i, entrada in enumerate(historial):
        with st.expander(f"📄 {entrada['nombre']}  —  {entrada['timestamp']}"):
            preview = "\n".join(entrada["markdown"].splitlines()[:5])
            st.code(preview, language="markdown")

            st.download_button(
                label="⬇ Descargar .md",
                data=entrada["markdown"],
                file_name=os.path.splitext(entrada["nombre"])[0] + ".md",
                mime="text/markdown",
                key=f"dl_{i}",  # índice evita colisión si mismo archivo sube dos veces
            )
