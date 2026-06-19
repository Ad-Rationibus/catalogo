import streamlit as st
import time

# ---------------------------------------------
# popombalo: Toast custom con posicionamiento
# ---------------------------------------------
#   mensaje: texto a mostrar
#   type: "success" | "warning" | "error" | "info"
#   vertical: "top" | "center" | "bottom"
#   horizontal: "left" | "center" | "right"
#   duration: duración en ms (default 3000)
# ---------------------------------------------

def popombalo(
    mensaje,
    type="success",
    vertical="bottom",
    horizontal="right",
    duration=3000
):

    # Iconos por tipo
    iconos = {
        "success": "✔️",
        "warning": "⚠️",
        "error":   "❌",
        "info":    "ℹ️"
    }

    # Colores de fondo por tipo
    colores = {
        "success": "#4CAF50",
        "warning": "#fffacd",
        "error":   "#F44336",
        "info":    "#2196F3"
    }

    # Colores de texto según contraste
    text_colors = {
        "success": "white",
        "warning": "black",
        "error":   "white",
        "info":    "white"
    }

    icono = iconos.get(type, "ℹ️")
    bg_color = colores.get(type, "#4CAF50")
    text_color = text_colors.get(type, "white")

    # Mapeo de posiciones
    vertical_map = {
        "top": "20px",
        "center": "50%",
        "bottom": "20px"
    }

    horizontal_map = {
        "left": "20px",
        "center": "50%",
        "right": "20px"
    }

    # Transformaciones para centrar
    transform = ""
    if vertical == "center" and horizontal == "center":
        transform = "transform: translate(-50%, -50%);"
    elif vertical == "center":
        transform = "transform: translateY(-50%);"
    elif horizontal == "center":
        transform = "transform: translateX(-50%);"

    # Contenedor temporal
    holder = st.empty()

    holder.markdown(f"""
        <div style="
            position: fixed;
            z-index: 999999;
            background: {bg_color};
            color: {text_color};
            padding: 12px 20px;
            border-radius: 8px;
            font-weight: 600;
            box-shadow: 0 2px 10px rgba(0,0,0,0.3);
            {transform}
            top: {vertical_map[vertical] if vertical != 'bottom' else 'auto'};
            bottom: {vertical_map[vertical] if vertical == 'bottom' else 'auto'};
            left: {horizontal_map[horizontal] if horizontal != 'right' else 'auto'};
            right: {horizontal_map[horizontal] if horizontal == 'right' else 'auto'};
        ">
            {icono} {mensaje}
        </div>
    """, unsafe_allow_html=True)

    time.sleep(duration / 1000)
    holder.empty()


# ---------------------------------------------
# snackbar: barra inferior estilo Material Design
# ---------------------------------------------
#   mensaje: texto a mostrar
#   type: "success" | "warning" | "error" | "info"
#   duration: duración en ms (default 3000)
# ---------------------------------------------

def snackbar(mensaje, type="info", duration=3000):

    # Colores de fondo por tipo
    colores = {
        "success": "#4CAF50",
        "warning": "#FFC107",
        "error":   "#F44336",
        "info":    "#2196F3"
    }

    # Colores de texto según contraste
    text_colors = {
        "success": "white",
        "warning": "black",
        "error":   "white",
        "info":    "white"
    }

    bg_color = colores.get(type, "#2196F3")
    text_color = text_colors.get(type, "white")

    holder = st.empty()

    holder.markdown(f"""
        <div style="
            position: fixed;
            bottom: 20px;
            left: 50%;
            transform: translateX(-50%);
            background: {bg_color};
            color: {text_color};
            padding: 14px 28px;
            border-radius: 6px;
            font-size: 15px;
            font-weight: 500;
            box-shadow: 0 3px 12px rgba(0,0,0,0.25);
            z-index: 999999;
        ">
            {mensaje}
        </div>
    """, unsafe_allow_html=True)

    time.sleep(duration / 1000)
    holder.empty()


def pedido_preview():
    """
    Devuelve una función que abre un modal con el pedido.
    Se usa así:

        mostrar = pedido_preview()
        mostrar(df, codigo, url)

    """
    @st.dialog("🧾 Pedido generado")
    def _mostrar(df, codigo, url):
        st.write(f"**Código del pedido:** {codigo}")
        for i, linea in df.iterrows():
            linea_dict = linea.to_dict()
            linea_dict["Cantidad"] = linea.get('Cantidad')
            linea_dict["Descripcion"] = linea.get('Descripcion')
            linea_dict["Precio"] = linea.get('Precio')
            importe = linea_dict['Cantidad'] * linea_dict['Precio']
            st.text(
                f"{linea_dict['Cantidad']}  {linea_dict['Descripcion']} "
                f"a ${linea_dict['Precio']:,.2f} c/u = ${importe:,.2f}"
            )
        bulto = df["Cantidad"].sum()
        total = df["Importe"].sum()
        st.write(f"### Total: ${total:,.2f} por {bulto} artículos")

        st.link_button("📲 Enviar por WhatsApp", url, type="primary")

    return _mostrar