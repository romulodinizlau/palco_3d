import streamlit as st
import streamlit.components.v1 as components
import base64

st.set_page_config(layout="wide")
st.title("Visualizador do Palco 3D")

def carregar_glb(caminho_arquivo):
    with open(caminho_arquivo, "rb") as arquivo:
        dados = arquivo.read()
    return base64.b64encode(dados).decode("utf-8")

# Caminho alterado para funcionar na internet
glb_convertido = carregar_glb("palco.glb")

codigo_html = f"""
<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.4.0/model-viewer.min.js"></script>
<model-viewer
    src="data:model/gltf-binary;base64,{glb_convertido}"
    camera-controls
    style="width: 100%; height: 700px; background-color: #1a1a1a;">
</model-viewer>
"""

components.html(codigo_html, height=710)