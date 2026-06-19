# -*- coding: utf-8 -*-
'''
Created on Sun Jun  7 11:52:17 2026
@author: Gustavo
'''

import streamlit as st
import pandas as pd
import os
import urllib.parse
from datetime import datetime
from Utils import (
    cargar_articulos, cargar_config_publicacion, cargar_datos_sitio,
    UPLOAD_PORTADA, cargar_datos_contacto
)
from components.footer import footer
from components.popombalo import popombalo, pedido_preview

# ============================================================
#   CACHE DE IMÁGENES (OPTIMIZACIÓN)
# ============================================================
@st.cache_data
def cargar_imagen_bytes(path):
    with open(path, "rb") as f:
        return f.read()

#-------------CONFIGURACION GENERAL--------------
st.set_page_config(layout='wide')
footer()

#-----------CSS GLOBAL PARA LAS CARDS---------------
st.markdown("""
<style>
.card-img img { border-radius: 10px; }
.card-field-title { font-weight: 600; color: #444; margin-bottom: -6px; }
div[data-baseweb="input"] { background-color: white !important; box-shadow: none !important; }
div[data-baseweb="input"] input { background-color: white !important; padding: 4px 8px !important; height: 16px !important; border: none !important; }
div[data-baseweb="input"] button { height: 16px !important; background-color: white !important; border: none !important; }
.badge-estado { display: inline-block; padding: 4px 10px; border-radius: 8px; font-size: 12px; font-weight: 600; color: white; margin-top: 4px; }
.badge-nuevo { background-color: #4CAF50; }
.badge-oferta { background-color: #E53935; }
.badge-sinstock { background-color: #757575; }
</style>
""", unsafe_allow_html=True)

#-------------FUNCION TARJETA--------------
def tarjeta_articulo(fila, campos_publicados, i):

    with st.container(key=f"card_{i}", autoscroll=True):

        col1, col2, col3 = st.columns([1,4,1], vertical_alignment='top')

        # -------- IMAGEN --------
        with col1:
            nombre_imagen = fila['Imagen']

            if (
                isinstance(nombre_imagen, str)
                and nombre_imagen.strip() != ''
                and os.path.exists(f'uploads/{nombre_imagen}')
            ):
                img_bytes = cargar_imagen_bytes(f'uploads/{nombre_imagen}')
                st.image(img_bytes, width=140)
            else:
                st.write('(Sin imagen)')

        # -------- CAMPOS --------
        with col2:
            n = len(campos_publicados)
            cols = st.columns(min(n, 5))

            for idx, campo in enumerate(campos_publicados):
                valor = fila[campo]
                target = cols[idx % len(cols)]

                target.write(f"**{campo}:**")

                if campo == 'Categoria':
                    target.write(valor)

                elif campo == 'Precio':
                    target.write(f"**${valor:,.0f}**")

                elif campo == 'Estado':
                    estado = str(valor).strip()
                    if estado == "":
                        target.write("—")
                    else:
                        colores = {
                            "Nuevo": "🟢",
                            "Oferta": "🔴",
                            "Sin stock": "⚫"
                        }
                        icono = colores.get(estado, "⚫")
                        target.write(f"{icono} {estado}")

                else:
                    target.write(valor)

        # -------- CANTIDAD --------
        with col3:
            st.write('**Cantidad**')
            st.number_input(
                '',
                min_value=0,
                step=1,
                key=f'cant_{i}',
                label_visibility='collapsed'
            )


# -------------- LOGIN ----------------
if "logueado" not in st.session_state:
    st.session_state.logueado = False
if "usuario" not in st.session_state:
    st.session_state.usuario = ""

colA, colB = st.columns([13, 2], vertical_alignment='bottom')
with colA:
    st.subheader('Catálogo de productos')

with colB:
    if not st.session_state.logueado:
        with st.popover("👤", width='content'):
            st.markdown("### Ingresar al sistema")

            usuario = st.text_input("Usuario", key="login_usuario")
            clave = st.text_input("Contraseña", type="password", key="login_clave")

            if st.button("Ingresar", key="btn_ingresar"):
                st.session_state.logueado = True
                st.session_state.usuario = usuario
                st.rerun()

    else:
        if st.button("👤 Cerrar sesión", key="btn_logout"):
            st.session_state.logueado = False
            st.session_state.usuario = ""
            st.rerun()

# -------------- CARGA DE DATOS ----------------
datos = cargar_datos_sitio()
datos_contacto = cargar_datos_contacto()

df = cargar_articulos()
campos_publicados = cargar_config_publicacion()

if not campos_publicados:
    popombalo('Todavía no se publicó el catálogo.',type='info', vertical='center', horizontal='center',duration=1500)
    st.stop()

if df.empty:
    popombalo('No hay articulos cargados.',type='info', vertical='center', horizontal='center',duration=1500)
    st.stop()

# ============================
#   FORMULARIO DE CANTIDADES
# ============================

with st.form("form_cantidades", clear_on_submit=True):
    with st.container(border=True, horizontal_alignment='center', autoscroll=True):
        for i, fila in df.iterrows():
            tarjeta_articulo(fila, campos_publicados, i)

    actualizar = st.form_submit_button("Actualizar pedido", type="primary")

if not actualizar:
    st.stop()

# ============================
#   RECOLECTAR SELECCION
# ============================

seleccionados = []
for i, fila in df.iterrows():
    cantidad = st.session_state.get(f"cant_{i}", 0)
    if cantidad > 0:
        fila_dict = fila.to_dict()
        fila_dict["Cantidad"] = cantidad
        fila_dict["Importe"] = fila.get("Precio", 0) * cantidad
        seleccionados.append(fila_dict)

if not seleccionados:
    popombalo("No hay artículos seleccionados.",type='warning', horizontal='center', vertical='center',duration=2000)
    st.stop()

df_sel = pd.DataFrame(seleccionados)
columnas_exportar = campos_publicados + ["Cantidad", "Importe"]
df_sel = df_sel[columnas_exportar]

ahora = datetime.now()
codigo_pedido = ahora.strftime("PED-%Y%m%d-%H%M%S")

nombre_sitio = datos.get("nombre", "tu sitio web")

lineas = []
lineas.append(f"Hola! Te mando el pedido que hice en tu sitio web '{nombre_sitio}'.")
lineas.append(f"Código de pedido: {codigo_pedido}")
lineas.append(f"Son {df_sel['Cantidad'].sum()} artículos por un total de ${df_sel['Importe'].sum():,.2f}")
lineas.append("")

for _, row in df_sel.iterrows():
    nombre = row.get("Descripcion", "Artículo")
    cantidad = row["Cantidad"]
    importe = row["Importe"]
    lineas.append(f"{nombre} x {cantidad} = ${importe:,.2f}")

lineas.append("")
lineas.append(f"TOTAL ARTÍCULOS: {df_sel['Cantidad'].sum()}")
lineas.append(f"TOTAL IMPORTE: ${df_sel['Importe'].sum():,.2f}")

mensaje = "\n".join(lineas)
mensaje_encoded = urllib.parse.quote(mensaje)

whatsapp = datos_contacto.get("whatsapp", "")
url = ""
if whatsapp:
    url = f"https://wa.me/{whatsapp}?text={mensaje_encoded}"
else:
    popombalo('No hay número de WhatsApp configurado en el sitio.',type='info', vertical='center', horizontal='center',duration=1500)
    st.stop()

# ============================
#   MOSTRAR PREVIEW EN MODAL
# ============================

mostrar = pedido_preview()
mostrar(df_sel, codigo_pedido, url)
