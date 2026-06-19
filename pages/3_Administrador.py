# -*- coding: utf-8 -*-
'''
Created on Fri Jun  5 22:14:01 2026
@author: Gustavo
'''

import streamlit as st
import pandas as pd
from streamlit_extras.specialized_inputs import specialized_text_input
from Utils import (
    cargar_articulos, guardar_articulos, guardar_config_publicacion,
    guardar_imagen, imagen_en_uso, borrar_imagen,
    DATOS_SITIO_DEFAULT, cargar_datos_sitio, guardar_datos_sitio, guardar_foto_portada,
    cargar_datos_contacto, guardar_datos_contacto, DATOS_CONTACTO_DEFAULT,
    cargar_config_contacto, guardar_config_contacto
)
from components.footer import footer

st.set_page_config(layout='wide')

# ------------------ CARGA INICIAL ------------------

if 'articulos' not in st.session_state:
    st.session_state.articulos = cargar_articulos()

# Asegurar columna Estado
if "Estado" not in st.session_state.articulos.columns:
    st.session_state.articulos["Estado"] = ""

st.subheader('Panel de administración')

# ------------------ PESTAÑAS ------------------
tab1, tab2, tab3 = st.tabs(['Administrar catálogo', 'Datos del sitio', 'Medios de contacto'])

# ------------------ TAB 1 — ADMINISTRAR CATÁLOGO ------------------
with tab1:

    # ------------------ TABLA EDITABLE ------------------

    opciones_estado = ["", "Nuevo", "Oferta", "Sin stock"]

    editado = st.data_editor(
        st.session_state.articulos,
        hide_index=True,
        key='editor',
        column_config={
            "Estado": st.column_config.SelectboxColumn(
                "Estado",
                options=opciones_estado,
                help="Seleccioná el estado del artículo"
            )
        }
    )

    # Guardado automático si el usuario edita algo
    if not editado.equals(st.session_state.articulos):
        st.session_state.articulos = editado
        guardar_articulos(editado)
        st.toast('Cambios guardados automáticamente', duration=1)

    col1, col2 = st.columns([0.8, 0.2])

    # ------------------ FORMULARIO DE ALTA ------------------
    with col1:
        with st.expander('Agregar artículo', expanded=False):
            with st.form('form_expander', clear_on_submit=True):
                codigo = st.number_input('Código de artículo', min_value=0, value=None)
                descripcion = st.text_input('Descripción del artículo')
                precio = st.number_input('Precio unitario', min_value=0, value=None)
                estado = st.selectbox("Estado del artículo", ["", "Nuevo", "Oferta", "Sin stock"])
                categoria = st.text_input('Categoría')
                imagen = st.file_uploader('Foto del artículo', type=['png', 'jpg', 'jpeg'])

                enviado = st.form_submit_button('Enviar')

        if enviado:

            nombre_imagen = guardar_imagen(imagen) if imagen else None

            nueva_fila = {
                'Codigo': codigo,
                'Descripcion': descripcion,
                'Precio': precio,
                'Estado': estado,
                'Categoria': categoria,
                'Imagen': nombre_imagen,
                'Eliminar': False
            }

            st.session_state.articulos = pd.concat(
                [st.session_state.articulos, pd.DataFrame([nueva_fila])],
                ignore_index=True
            )

            guardar_articulos(st.session_state.articulos)

            st.toast(f'Se cargó el artículo: {descripcion}', duration=1)
            st.rerun()

    # ------------------ ELIMINAR ARTÍCULOS ------------------

    with col2:
        if st.button('Eliminar artículo', width='stretch', type='primary'):
            df_actual = st.session_state.articulos.copy()

            filas_a_eliminar = df_actual[df_actual['Eliminar'] == True]

            for _, fila in filas_a_eliminar.iterrows():
                nombre_imagen = fila['Imagen']

                if nombre_imagen and not imagen_en_uso(df_actual, nombre_imagen):
                    borrado = borrar_imagen(nombre_imagen)
                    if not borrado:
                        st.warning(f'No se pudo borrar la imagen: {nombre_imagen}')

            st.session_state.articulos = df_actual[df_actual['Eliminar'] == False]

            guardar_articulos(st.session_state.articulos)
            st.toast('Se eliminaron los artículos seleccionados', duration=1)
            st.rerun()

    # ------------------ PUBLICAR CATALOGO ------------------
    st.markdown('---')
    st.subheader('Publicar catálogo')

    col1, col2 = st.columns([0.8, 0.2], vertical_alignment='bottom')
    with col1:
        campos_disponibles = ['Codigo', 'Descripcion', 'Precio', 'Estado','Categoria']
        campos_a_publicar = st.segmented_control(
            'Seleccioná los campos que querés publicar', campos_disponibles, selection_mode="multi"
        )

    with col2:
        if st.button('Publicar', width='stretch', type='primary'):
            guardar_config_publicacion(campos_a_publicar)
            st.toast('Configuración publicada', duration=2)

# ------------------ TAB 2 — DATOS DEL SITIO ------------------
with tab2:

    datos_actuales = cargar_datos_sitio()

    col1, col2 = st.columns([3,1])

    with col1:
        with st.form('form_sitio', clear_on_submit=False):
            tu_nombre = st.text_input(
                'Nombre del Sitio',
                value=datos_actuales.get('nombre', '')
            )

            tu_presentacion = st.text_area(
                'Texto de Presentación',
                value=datos_actuales.get('presentacion', '')
            )

            foto_presentacion = st.file_uploader(
                'Foto de portada',
                type=['png', 'jpg', 'jpeg']
            )

            enviado = st.form_submit_button('Guardar')

    with col2:
        reset = st.button('Resetear valores por defecto', type='primary')

    if enviado:
        nombre_foto = guardar_foto_portada(foto_presentacion) if foto_presentacion else datos_actuales.get('foto')

        nuevos_datos = {
            'nombre': tu_nombre,
            'presentacion': tu_presentacion,
            'foto': nombre_foto
        }

        guardar_datos_sitio(nuevos_datos)
        st.toast('Datos del sitio guardados correctamente', duration=1)

    if reset:
        guardar_datos_sitio(DATOS_SITIO_DEFAULT)
        st.toast('Valores restablecidos a los valores por defecto', duration=1)
        st.rerun()

# ------------------ TAB 3 — CONTACTO ------------------
with tab3:

    datos = cargar_datos_contacto()
    publicados = cargar_config_contacto()

    with st.form('form_contacto', clear_on_submit=False):

        col1, col2, col3 = st.columns([1, 1, 1])

        with col1:
            email = specialized_text_input("Correo Electrónico", input_type="email", value=datos.get('email', ''))
            whatsapp = st.text_input('WhatsApp', value=datos.get('whatsapp', ''))

        with col2:
            tiktok = st.text_input('TikTok', value=datos.get('tiktok', ''))
            instagram = st.text_input('Instagram', value=datos.get('instagram', ''))

        with col3:
            facebook = st.text_input('Facebook', value=datos.get('facebook', ''))
            youtube = st.text_input('YouTube', value=datos.get('youtube', ''))

        guardado = st.form_submit_button('Guardar')

    col1, col2, col3 = st.columns([0.8,0.15,0.15], vertical_alignment='bottom')
    with col1:
        medios = ['email', 'whatsapp', 'instagram', 'tiktok', 'facebook', 'youtube']
        seleccion = st.segmented_control(
            'Seleccioná los medios de contacto que querés publicar', medios, selection_mode="multi"
        )

    with col2:
        pub = st.button('Publicar medios', width='stretch', type='primary')

    with col3:
        reset = st.button('Reiniciar medios', width='stretch', type='primary')

    if guardado:
        nuevos = {
            'email': email,
            'whatsapp': whatsapp,
            'instagram': instagram,
            'tiktok': tiktok,
            'facebook': facebook,
            'youtube': youtube
        }
        guardar_datos_contacto(nuevos)
        st.success('Medios de contacto guardados correctamente')

    if pub:
        guardar_config_contacto(seleccion)
        st.success('Medios de contacto publicados correctamente')

    if reset:
        guardar_datos_contacto(DATOS_CONTACTO_DEFAULT)
        guardar_config_contacto([])
        st.warning('Medios de contacto reiniciados')
        st.rerun()

footer()