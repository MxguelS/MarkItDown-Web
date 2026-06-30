# MarkItDown Web

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![MarkItDown](https://img.shields.io/badge/MarkItDown-Microsoft-00A4EF?style=for-the-badge&logo=microsoftedge&logoColor=white)](https://github.com/microsoft/markitdown)

Interfaz web para [MarkItDown](https://github.com/microsoft/markitdown) de Microsoft. Sube un archivo, obtén Markdown limpio.

---

## Formatos soportados

| Categoría | Extensiones |
|-----------|-------------|
| Documentos | PDF, DOCX, DOC, EPUB, MSG |
| Presentaciones | PPTX, PPT |
| Hojas de cálculo | XLSX, XLS, CSV |
| Datos / Web | JSON, XML, HTML, HTM |
| Imágenes | JPG, JPEG, PNG |
| Audio | WAV, MP3 |
| Otros | ZIP, IPYNB |

---

## Instalación

```bash
git clone <url-del-repo>
cd markitdown-web
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Uso

```bash
streamlit run app.py
```

Abre `http://localhost:8501` en el navegador.

1. Sube un archivo desde la página principal.
2. Revisa el resultado en las pestañas **Markdown** o **Vista previa**.
3. Descárgalo como `.md`.

El historial de conversiones de la sesión está en la página **Historial** (barra lateral).

---

## Estructura

```
markitdown-web/
├── app.py                # Página principal
├── pages/
│   └── 1_Historial.py   # Historial de la sesión
├── .streamlit/
│   └── config.toml      # Tema visual
└── requirements.txt
```
