# -*- coding: utf-8 -*-
"""
Created on Mon Jun  8 21:45:04 2026

@author: gdv19
"""

import streamlit as st
from Utils import cargar_datos_contacto, cargar_config_contacto
from components.footer import footer

st.set_page_config(layout="wide")

st.subheader('Comunicate con nosotros')

# ------------------ ESTILOS DE LAS CARDS ------------------
st.markdown("""
<style>
.contact-card {
    background: #ffffff;
    padding: 8px 14px;
    border-radius: 12px;
    border: 1px solid #e5e5e5;
    margin-bottom: 10px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    transition: all 0.2s ease-in-out;
    font-size: 15px;
}
.contact-card:hover {
    box-shadow: 0 4px 10px rgba(0,0,0,0.12);
    transform: translateY(-2px);
}
.contact-icon {
    width: 22px;
    height: 22px;
    display: inline-block;
    vertical-align: middle;
    margin-right: 8px;
}
</style>
""", unsafe_allow_html=True)

footer()

datos = cargar_datos_contacto()
publicados = cargar_config_contacto()

if not publicados:
    st.info("No hay datos de contacto publicados.")
else:
    for campo in publicados:
        valor = datos.get(campo, "")
        if not valor:
            continue

        # ------------------ EMAIL ------------------
        if campo == "email":
            st.markdown(
                f"""
                <div class='contact-card'>
                    <span class='contact-icon'>
                        <svg viewBox="0 0 24 24" fill="#444">
                            <path d="M12 13.065L.015 6h23.97L12 13.065zM12 15.135L0 8.07V18h24V8.07l-12 7.065z"/>
                        </svg>
                    </span>
                    <a href='mailto:{valor}'>{valor}</a>
                </div>
                """,
                unsafe_allow_html=True
            )

        # ------------------ WHATSAPP ------------------
        elif campo == "whatsapp":
            st.markdown(
                f"""
                <div class='contact-card'>
                    <span class='contact-icon'>
                        <svg viewBox="0 0 24 24" fill="#25D366">
                            <path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.472-.148-.67.149-.198.297-.768.967-.94 1.165-.173.198-.347.223-.644.074-.297-.149-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.372-.025-.521-.074-.149-.669-1.611-.916-2.207-.242-.579-.487-.5-.67-.51-.173-.008-.372-.01-.571-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.095 3.2 5.077 4.487.709.306 1.262.489 1.694.626.712.227 1.36.195 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.999-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.886 9.884"/>
                        </svg>
                    </span>
                    <a href='https://wa.me/{valor}' target='_blank'>{valor}</a>
                </div>
                """,
                unsafe_allow_html=True
            )

        # ------------------ INSTAGRAM ------------------
        elif campo == "instagram":
            url = valor if valor.startswith("http") else f"https://instagram.com/{valor}"
            st.markdown(
                f"""
                <div class='contact-card'>
                    <span class='contact-icon'>
                        <svg viewBox="0 0 24 24" fill="#E4405F">
                            <path d="M12 2.163c3.204 0 3.584.012 4.85.07 1.366.062 2.633.35 3.608 1.325.975.975 1.263 2.242 1.325 3.608.058 1.266.07 1.646.07 4.85s-.012 3.584-.07 4.85c-.062 1.366-.35 2.633-1.325 3.608-.975.975-2.242 1.263-3.608 1.325-1.266.058-1.646.07-4.85.07s-3.584-.012-4.85-.07c-1.366-.062-2.633-.35-3.608-1.325-.975-.975-1.263-2.242-1.325-3.608C2.175 15.747 2.163 15.367 2.163 12s.012-3.584.07-4.85c.062-1.366.35-2.633 1.325-3.608.975-.975 2.242-1.263 3.608-1.325C8.416 2.175 8.796 2.163 12 2.163zm0 3.89a5.108 5.108 0 110 10.216 5.108 5.108 0 010-10.216zm0 1.838a3.27 3.27 0 100 6.54 3.27 3.27 0 000-6.54zm4.406-3.015a1.2 1.2 0 110 2.4 1.2 1.2 0 010-2.4z"/>
                        </svg>
                    </span>
                    <a href='{url}' target='_blank'>{valor}</a>
                </div>
                """,
                unsafe_allow_html=True
            )

        # ------------------ TIKTOK ------------------
        elif campo == "tiktok":
            url = valor if valor.startswith("http") else f"https://www.tiktok.com/@{valor}"
            st.markdown(
                f"""
                <div class='contact-card'>
                    <span class='contact-icon'>
                        <svg viewBox="0 0 24 24" fill="#000000">
                            <path d="M12.525 2.003c1.09 0 2.18.004 3.27-.002.07 1.53.63 2.99 1.64 4.16 1.01 1.17 2.39 1.93 3.9 2.13v3.27c-1.33-.04-2.66-.36-3.87-.93-.53-.25-1.03-.55-1.51-.89-.01 2.33.01 4.66-.01 6.99-.03 1.32-.36 2.66-1.03 3.8-.64 1.13-1.62 2.07-2.79 2.64-1.18.58-2.53.78-3.84.61-1.33-.17-2.6-.73-3.63-1.6-1.04-.87-1.82-2.03-2.23-3.32-.41-1.29-.45-2.68-.12-3.99.33-1.31 1.03-2.52 2.03-3.45 1-.93 2.27-1.55 3.62-1.76.69-.11 1.39-.12 2.09-.04v3.32c-.47-.15-.98-.18-1.47-.08-.5.1-.97.33-1.36.67-.4.34-.71.78-.9 1.27-.19.49-.25 1.03-.17 1.55.08.52.3 1.02.63 1.43.33.41.76.73 1.25.93.49.2 1.03.26 1.55.17.52-.09 1.01-.32 1.41-.66.4-.34.71-.78.9-1.27.19-.49.25-1.03.17-1.55-.01-4.36-.01-8.72 0-13.08z"/>
                        </svg>
                    </span>
                    <a href='{url}' target='_blank'>{valor}</a>
                </div>
                """,
                unsafe_allow_html=True
            )

        # ------------------ FACEBOOK ------------------
        elif campo == "facebook":
            url = valor if valor.startswith("http") else f"https://facebook.com/{valor}"
            st.markdown(
                f"""
                <div class='contact-card'>
                    <span class='contact-icon'>
                        <svg viewBox="0 0 24 24" fill="#1877F2">
                            <path d="M22.675 0H1.325C.593 0 0 .593 0 1.326v21.348C0 23.407.593 24 1.325 24h11.495v-9.294H9.691v-3.622h3.129V8.413c0-3.1 1.893-4.788 4.659-4.788 1.325 0 2.463.099 2.795.143v3.24l-1.918.001c-1.504 0-1.795.715-1.795 1.763v2.313h3.587l-.467 3.622h-3.12V24h6.116C23.407 24 24 23.407 24 22.674V1.326C24 .593 23.407 0 22.675 0"/>
                        </svg>
                    </span>
                    <a href='{url}' target='_blank'>{valor}</a>
                </div>
                """,
                unsafe_allow_html=True
            )

        # ------------------ YOUTUBE ------------------
        elif campo == "youtube":
            url = valor if valor.startswith("http") else f"https://youtube.com/{valor}"
            st.markdown(
                f"""
                <div class='contact-card'>
                    <span class='contact-icon'>
                        <svg viewBox="0 0 24 24" fill="#FF0000">
                    <path d="M23.498 6.186a2.974 2.974 0 00-2.09-2.103C19.691 3.5 12 3.5 12 3.5s-7.691 0-9.408.583A2.974 2.974 0 00.502 6.186C0 7.91 0 12 0 12s0 4.09.502 5.814a2.974 2.974 0 002.09 2.103C4.309 20.5 12 20.5 12 20.5s7.691 0 9.408-.583a2.974 2.974 0 002.09-2.103C24 16.09 24 12 24 12s0-4.09-.502-5.814zM9.75 15.568V8.432L15.818 12 9.75 15.568z"/>
                </svg>
            </span>
            <a href='{url}' target='_blank'>{valor}</a>
        </div>
        """,
        unsafe_allow_html=True
    )

# ------------------ OTROS CAMPOS ------------------
        else:
            st.markdown(
                f"""
                <div class='contact-card'>
                    <b>{campo.capitalize()}:</b> {valor}
                </div>
                """,
                unsafe_allow_html=True
            )