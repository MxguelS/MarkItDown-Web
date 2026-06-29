import tempfile
import os
from datetime import datetime
import streamlit as st
from markitdown import MarkItDown

st.set_page_config(page_title="MarkItDown Web", layout="wide")

st.title("MarkItDown Web")
st.caption(
    "Convierte archivos a Markdown. Formatos soportados: "
    "PDF, Word, PowerPoint, Excel, imágenes, audio, HTML, CSV, JSON, XML, ZIP, Jupyter."
)

FORMATOS = [
    "pdf", "docx", "doc", "pptx", "ppt",
    "xlsx", "xls", "csv", "json", "xml",
    "html", "htm", "zip", "ipynb",
    "jpg", "jpeg", "png", "wav", "mp3", "msg", "epub",
]

archivo = st.file_uploader("Sube un archivo", type=FORMATOS)

if archivo:
    with st.spinner("Convirtiendo..."):
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=os.path.splitext(archivo.name)[1]
        ) as tmp:
            tmp.write(archivo.read())
            tmp_path = tmp.name

        try:
            resultado = MarkItDown().convert(tmp_path).text_content
        finally:
            os.unlink(tmp_path)

    if "historial" not in st.session_state:
        st.session_state["historial"] = []

    st.session_state["historial"].insert(0, {
        "nombre": archivo.name,
        "markdown": resultado,
        "timestamp": datetime.now().strftime("%H:%M:%S"),
    })

    tab_raw, tab_preview = st.tabs(["Markdown (texto)", "Vista previa"])

    with tab_raw:
        st.code(resultado, language="markdown")

    with tab_preview:
        st.markdown(resultado)

    st.download_button(
        label="⬇Descargar .md",
        data=resultado,
        file_name=os.path.splitext(archivo.name)[0] + ".md",
        mime="text/markdown",
    )
