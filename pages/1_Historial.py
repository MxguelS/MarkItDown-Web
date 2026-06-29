import os
import streamlit as st

st.set_page_config(page_title="Historial — MarkItDown Web", layout="wide")

st.title("Historial de conversiones")

historial = st.session_state.get("historial", [])

if not historial:
    st.info("Aún no hay conversiones en esta sesión.")
else:
    if st.button("🗑️ Limpiar historial"):
        st.session_state["historial"] = []
        st.rerun()

    for entrada in historial:
        with st.expander(f"{entrada['nombre']}  —  {entrada['timestamp']}"):
            preview = "\n".join(entrada["markdown"].splitlines()[:5])
            st.code(preview, language="markdown")

            st.download_button(
                label="⬇ Descargar .md",
                data=entrada["markdown"],
                file_name=os.path.splitext(entrada["nombre"])[0] + ".md",
                mime="text/markdown",
                key=f"dl_{entrada['nombre']}_{entrada['timestamp']}",
            )
