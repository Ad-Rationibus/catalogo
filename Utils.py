# -*- coding: utf-8 -*-
'''
Created on Sat Jun  6 23:48:59 2026
@author: gdv19
'''

import os
import sqlite3
import json
import pandas as pd

# ============================
#   RUTAS PERSISTENTES
# ============================

# Si existe /data → estamos en hosting con volumen persistente
if os.path.exists('/data'):
    DB_PATH = '/data/catalogo.db'
    UPLOAD_FOLDER = '/data/uploads'
else:
    DB_PATH = 'catalogo.db'
    UPLOAD_FOLDER = 'uploads'

# Crear carpeta de uploads si no existe
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# ============================
#   ARTÍCULOS
# ============================

def cargar_articulos():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS articulos (
            Codigo INTEGER,
            Descripcion TEXT,
            Precio INTEGER,
            Estado TEXT,
            Categoria TEXT,
            Imagen TEXT,
            Eliminar BOOLEAN
        )
    ''')

    df = pd.read_sql('SELECT * FROM articulos', conn)
    conn.close()

    # Convertir 0/1 → True/False
    if 'Eliminar' in df.columns:
        df['Eliminar'] = df['Eliminar'].astype(bool)

    return df


def guardar_articulos(df):
    conn = sqlite3.connect(DB_PATH)
    df.to_sql('articulos', conn, if_exists='replace', index=False)
    conn.close()


# ============================
#   CONFIG PUBLICACIÓN
# ============================

def guardar_config_publicacion(campos):
    conn = sqlite3.connect(DB_PATH)
    conn.execute('CREATE TABLE IF NOT EXISTS config_publicacion (id INTEGER PRIMARY KEY, campos TEXT)')
    conn.execute('DELETE FROM config_publicacion')
    conn.execute('INSERT INTO config_publicacion (id, campos) VALUES (1, ?)', (json.dumps(campos),))
    conn.commit()
    conn.close()


def cargar_config_publicacion():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('CREATE TABLE IF NOT EXISTS config_publicacion (id INTEGER PRIMARY KEY, campos TEXT)')
    cur = conn.execute('SELECT campos FROM config_publicacion WHERE id = 1')
    row = cur.fetchone()
    conn.close()

    return json.loads(row[0]) if row else []


# ============================
#   IMÁGENES
# ============================

def guardar_imagen(imagen):
    if imagen is None:
        return None

    nombre = imagen.name.replace(" ", "_")
    ruta = os.path.join(UPLOAD_FOLDER, nombre)

    with open(ruta, 'wb') as f:
        f.write(imagen.getbuffer())

    return nombre


def borrar_imagen(nombre_imagen):
    # Si es NaN, None, float, o string vacío → no borrar nada
    if not isinstance(nombre_imagen, str) or nombre_imagen.strip() == '':
        return False

    ruta = os.path.join(UPLOAD_FOLDER, nombre_imagen)

    if os.path.exists(ruta):
        try:
            os.remove(ruta)
            return True
        except Exception:
            return False

    return False


def imagen_en_uso(df, nombre_imagen):
    if not nombre_imagen:
        return False

    usos = df['Imagen'].fillna('').tolist().count(nombre_imagen)
    return usos > 1

# ============================
#   DATOS DEL SITIO
# ============================

RUTA_SITIO = os.path.join(os.path.dirname(DB_PATH), "sitio.json")
UPLOAD_PORTADA = os.path.join(os.path.dirname(DB_PATH), "uploads_portada")
DATOS_SITIO_DEFAULT = {
    "nombre": "Mi Sitio Web",
    "presentacion": "Bienvenido a mi página",
    "foto": ""
}


if not os.path.exists(UPLOAD_PORTADA):
    os.makedirs(UPLOAD_PORTADA)

def cargar_datos_sitio():
    if not os.path.exists(RUTA_SITIO):
        return DATOS_SITIO_DEFAULT.copy()

    with open(RUTA_SITIO, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_datos_sitio(data):
    with open(RUTA_SITIO, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def guardar_foto_portada(file):
    if not file:
        return None

    nombre = "portada_" + file.name.replace(" ", "_")
    ruta = os.path.join(UPLOAD_PORTADA, nombre)

    with open(ruta, "wb") as f:
        f.write(file.getbuffer())

    return nombre

# ============================
#   DATOS DE CONTACTO
# ============================

DATOS_CONTACTO_DEFAULT = {
    "email": "",
    "whatsapp": "",
    "instagram": "",
    "tiktok": "",
    "facebook": "",
    "youtube": ""
}

RUTA_CONTACTO = os.path.join(os.path.dirname(DB_PATH), "contacto.json")

def cargar_datos_contacto():
    if not os.path.exists(RUTA_CONTACTO):
        return DATOS_CONTACTO_DEFAULT.copy()

    with open(RUTA_CONTACTO, "r", encoding="utf-8") as f:
        return json.load(f)


def guardar_datos_contacto(data):
    with open(RUTA_CONTACTO, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# ============================
#   CONFIG CONTACTO PUBLICADO
# ============================

def guardar_config_contacto(campos):
    conn = sqlite3.connect(DB_PATH)
    conn.execute('CREATE TABLE IF NOT EXISTS config_contacto (id INTEGER PRIMARY KEY, campos TEXT)')
    conn.execute('DELETE FROM config_contacto')
    conn.execute('INSERT INTO config_contacto (id, campos) VALUES (1, ?)', (json.dumps(campos),))
    conn.commit()
    conn.close()

def cargar_config_contacto():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('CREATE TABLE IF NOT EXISTS config_contacto (id INTEGER PRIMARY KEY, campos TEXT)')
    cur = conn.execute('SELECT campos FROM config_contacto WHERE id = 1')
    row = cur.fetchone()
    conn.close()

    return json.loads(row[0]) if row else []