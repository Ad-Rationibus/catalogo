# -*- coding: utf-8 -*-
'''
Created on Fri Jun  5 22:14:01 2026
@author: Gustavo
'''

import streamlit as st
import os
from components.footer import footer
from Utils import cargar_datos_sitio, UPLOAD_PORTADA

st.set_page_config(layout="wide")

datos = cargar_datos_sitio()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Oswald:wght@300;400;500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@300;400;600&display=swap');
</style>
""", unsafe_allow_html=True)

st.markdown(
    f"""
    <h1 style="
        text-align:center;
        font-family:'Bebas Neue', sans-serif;
        font-style:italic;
        font-size:48px;
        font-weight:700;
        margin-bottom:20px;
        letter-spacing:1px;
        text-transform:uppercase;
    ">
        {datos['nombre']}
    </h1>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.markdown(
        f"""
        <div style="
        text-align:justify;
        font-family:'Source Sans 3', sans-serif;
        font-style:italic;
        font-size:18px;
        line-height:1.6;
        ">
            {datos['presentacion']}
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    if datos.get("foto"):
        ruta = os.path.join(UPLOAD_PORTADA, datos["foto"])
        if os.path.exists(ruta):
            st.image(ruta, width="stretch")

footer()