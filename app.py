import tempfile
import os
from datetime import datetime
import streamlit as st
from markitdown import MarkItDown

st.set_page_config(
    page_title="MarkItDown Web",
    page_icon="📄",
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

/* Elemento firma: borde pulsante en la zona de drop */
[data-testid="stFileUploadDropzone"] {
    border: 2px dashed #6e5000 !important;
    border-radius: 10px !important;
    background: #161b22 !important;
    transition: border-color 0.25s, box-shadow 0.25s;
    animation: pulse-gold 2.8s ease-in-out infinite;
}
[data-testid="stFileUploadDropzone"]:hover {
    border-color: #d4a017 !important;
    box-shadow: 0 0 18px rgba(212, 160, 23, 0.25);
    animation: none;
}
@keyframes pulse-gold {
    0%, 100% { border-color: #6e5000 !important; }
    50%       { border-color: #d4a017 !important; }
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

[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    color: #d4a017 !important;
    border-bottom: 2px solid #d4a017 !important;
}

[data-testid="stCaptionContainer"] p { color: #6e7681 !important; }
</style>
""", unsafe_allow_html=True)

FORMATOS = [
    "pdf", "docx", "doc", "pptx", "ppt",
    "xlsx", "xls", "csv", "json", "xml",
    "html", "htm", "zip", "ipynb",
    "jpg", "jpeg", "png", "wav", "mp3", "msg", "epub",
]

st.title("MarkItDown Converter")
st.caption(
    "Convierte archivos a Markdown — "
    "PDF, Word, PowerPoint, Excel, imágenes, audio, HTML, CSV, JSON, XML, ZIP, Jupyter."
)

archivo = st.file_uploader("Sube un archivo", type=FORMATOS)

if archivo:
    with st.spinner("Convirtiendo..."):
        # delete=False: markitdown lee desde ruta en disco, no desde el stream
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=os.path.splitext(archivo.name)[1]  # extensión determina el formato
        ) as tmp:
            tmp.write(archivo.read())
            tmp_path = tmp.name

        try:
            resultado = MarkItDown().convert(tmp_path).text_content
        finally:
            os.unlink(tmp_path)  # limpia aunque la conversión falle

    if "historial" not in st.session_state:
        st.session_state["historial"] = []

    st.session_state["historial"].insert(0, {
        "nombre": archivo.name,
        "markdown": resultado,
        "timestamp": datetime.now().strftime("%H:%M:%S"),
    })

    tab_raw, tab_preview = st.tabs(["Markdown", "Vista previa"])

    with tab_raw:
        st.code(resultado, language="markdown")

    with tab_preview:
        st.markdown(resultado)

    st.download_button(
        label="⬇ Descargar .md",
        data=resultado,
        file_name=os.path.splitext(archivo.name)[0] + ".md",
        mime="text/markdown",
    )
