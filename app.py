# app.py: la pantalla de la app.
# Los resultados vienen de logica.py; aquí solo se muestran.
# La app tiene una página de inicio y una página por pregunta. El diseño es libre:
# los colores y la tipografía se cambian en .streamlit/config.toml, y aquí se puede
# agregar lo que haga falta para que la app se vea bien.

import streamlit as st

# Ejecutar este archivo en Thonny (F5) abre la app en el navegador
if not st.runtime.exists():
    import sys
    from streamlit.web import cli
    sys.argv = ["streamlit", "run", __file__, "--server.runOnSave", "true", "--server.showEmailPrompt", "false"]
    sys.exit(cli.main())

import logica

st.set_page_config(page_title="G Estadistics", layout="wide")


def inicio():
    st.title("G Estadistics")
    st.markdown("*Analiza el comportamiento de compra por dispositivo, la recurrencia de recompradores y la conversión de visitas en la tienda de Google.*")
    st.divider()

    disp = logica.estadistica_dispositivos()
    comp = logica.estadistica_tipos_compradores()
    pag = logica.estadistica_pagina()

    # Las tres secciones de análisis, una por columna
    columna_1, columna_2, columna_3 = st.columns(3)
    with columna_1:
        st.caption("PREGUNTA 1 · DISPOSITIVOS")
        st.subheader("¿Qué dispositivos compran más?")
        st.write(disp["resumen"])
    with columna_2:
        st.caption("PREGUNTA 2 · RECOMPRADORES")
        st.subheader("¿Son más clientes recurrentes o no recurrentes?")
        st.write(comp["resumen"])
    with columna_3:
        st.caption("PREGUNTA 3 · CONVERSIÓN")
        st.subheader("¿Qué tantos de los que visitaron compraron?")
        st.write(pag["resumen"])

    st.divider()
    st.caption(f"La app analiza las {len(logica.filas)} filas de {logica.ARCHIVO}.")


def pregunta_1():
    st.caption("PREGUNTA 1")
    st.title("¿Qué dispositivos compran más?")

    disp = logica.estadistica_dispositivos()

    with st.container(border=True):
        st.caption("RESPUESTA")
        st.header(disp["titulo"])
        st.write(disp["resumen"])

    st.subheader("Compras por dispositivo")
    st.bar_chart({"Grupo": disp["nombres"], "Valor": disp["valores"]}, x="Grupo", y="Valor", sort=False)

    st.subheader("Cómo se calculó")
    st.markdown("""
1. Se recorren las filas de la base de datos con un ciclo `while` y se filtran aquellas donde `compro` es `"Si"`.
2. Se acumula el total de compras por cada valor de `dispositivo` usando listas y condicionales.
3. Se ordenan los dispositivos de mayor a menor y se calcula el porcentaje sobre el total de compras.
""")


def pregunta_2():
    st.caption("PREGUNTA 2")
    st.title("¿Son más clientes recurrentes o no recurrentes?")

    comp = logica.estadistica_tipos_compradores()

    with st.container(border=True):
        st.caption("RESPUESTA")
        st.header(comp["titulo"])
        st.write(comp["resumen"])

    st.subheader("Compradores recurrentes vs. primera visita")
    st.bar_chart({"Grupo": comp["nombres"], "Valor": comp["valores"]}, x="Grupo", y="Valor", sort=False)

    st.subheader("Cómo se calculó")
    st.markdown("""
1. Se recorren los registros donde `compro` es `"Si"` con un ciclo `while`.
2. Se clasifican las compras según si `visitante` es `"Recurrente"` o `numero_visita > 1`, frente a las de primera visita.
3. Se comparan ambos totales y sus porcentajes dentro del total de compras.
""")


def pregunta_3():
    st.caption("PREGUNTA 3")
    st.title("¿Qué tantos de los que visitaron compraron?")

    pag = logica.estadistica_pagina()

    with st.container(border=True):
        st.caption("RESPUESTA")
        st.header(pag["titulo"])
        st.write(pag["resumen"])

    st.subheader("Visitas con compra vs. sin compra")
    st.bar_chart({"Grupo": pag["nombres"], "Valor": pag["valores"]}, x="Grupo", y="Valor", sort=False)

    st.subheader("Cómo se calculó")
    st.markdown("""
1. Se recorren todas las visitas registradas en el archivo CSV con un ciclo `while`.
2. Se cuentan por separado las filas con `compro == "Si"` y las que tienen `compro == "No"`.
3. Se obtienen los totales y porcentajes de conversión frente al total de visitas.
""")


# Las páginas de la app, en el orden del menú. El nombre de cada página se puede cambiar.
pagina = st.navigation([
    st.Page(inicio, title="Inicio", default=True),
    st.Page(pregunta_1, title="¿Qué dispositivos compran más?"),
    st.Page(pregunta_2, title="¿Son más clientes recurrentes o no recurrentes?"),
    st.Page(pregunta_3, title="¿Qué tantos de los que visitaron compraron?"),
])

# La barra lateral presenta a la persona para quien es la app
with st.sidebar:
    with st.container(border=True):
        st.caption("ESTA APP ES PARA")
        st.markdown("**Gerente de la tienda de Google**")
        st.write("Lidera la operación comercial de la tienda en línea y analiza el comportamiento de los visitantes.")
        st.caption("SU DECISIÓN")
        st.write("Definir en qué dispositivos enfocar la experiencia de compra, cómo retener recompradores y cómo mejorar la conversión de visitas.")

pagina.run()