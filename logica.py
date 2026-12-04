# logica.py: el análisis de la app.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar

# Nombre del archivo CSV: cambiarlo por el de la base de datos que te fue asignada
ARCHIVO = "visitas_tienda_en_linea.csv"

filas = cargar(ARCHIVO)


def es_compra(valor):
    texto = str(valor).strip().lower()
    texto = texto.replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
    if texto == "si" or texto == "yes" or texto == "true" or texto == "1":
        return True
    return False


def estadistica_dispositivos():
    dispositivos = []
    conteos = []

    idx = 0
    while idx < len(filas):
        fila = filas[idx]
        if es_compra(fila["compro"]):
            disp = str(fila["dispositivo"]).strip()
            if disp in dispositivos:
                pos = dispositivos.index(disp)
                conteos[pos] = conteos[pos] + 1
            else:
                dispositivos.append(disp)
                conteos.append(1)
        idx = idx + 1

    i = 0
    while i < len(conteos):
        j = i + 1
        while j < len(conteos):
            if conteos[j] > conteos[i]:
                conteos[i], conteos[j] = conteos[j], conteos[i]
                dispositivos[i], dispositivos[j] = dispositivos[j], dispositivos[i]
            j = j + 1
        i = i + 1

    total_compras = 0
    k = 0
    while k < len(conteos):
        total_compras = total_compras + conteos[k]
        k = k + 1

    if len(dispositivos) > 0:
        mejor_disp = dispositivos[0]
        mejor_cant = conteos[0]
        if total_compras > 0:
            porcentaje = round((mejor_cant / total_compras) * 100, 1)
        else:
            porcentaje = 0.0
        titulo = f"{mejor_disp} ({mejor_cant} compras)"
        resumen = f"El dispositivo con más compras es {mejor_disp} con {mejor_cant} de {total_compras} compras ({porcentaje}%)."
    else:
        titulo = "Sin compras registradas"
        resumen = "No se encontraron compras en la base de datos."

    return {
        "titulo": titulo,
        "resumen": resumen,
        "nombres": dispositivos,
        "valores": conteos,
        "total_compras": total_compras,
    }


def estadistica_tipos_compradores():
    frecuentes_compras = 0
    no_frecuentes_compras = 0

    idx = 0
    while idx < len(filas):
        fila = filas[idx]
        if es_compra(fila["compro"]):
            tipo_vis = str(fila["visitante"]).strip().lower()
            num_vis = int(fila["numero_visita"])
            if tipo_vis == "recurrente" or num_vis > 1:
                frecuentes_compras = frecuentes_compras + 1
            else:
                no_frecuentes_compras = no_frecuentes_compras + 1
        idx = idx + 1

    total = frecuentes_compras + no_frecuentes_compras
    if total > 0:
        pct_frecuentes = round((frecuentes_compras / total) * 100, 1)
        pct_no_frecuentes = round((no_frecuentes_compras / total) * 100, 1)
    else:
        pct_frecuentes = 0.0
        pct_no_frecuentes = 0.0

    if frecuentes_compras >= no_frecuentes_compras:
        titulo = f"Predominan recurrentes ({pct_frecuentes}%)"
        resumen = f"De {total} compras, {frecuentes_compras} ({pct_frecuentes}%) son de visitantes recurrentes o con más de una visita, y {no_frecuentes_compras} ({pct_no_frecuentes}%) de primera visita."
    else:
        titulo = f"Predominan no recurrentes ({pct_no_frecuentes}%)"
        resumen = f"De {total} compras, {no_frecuentes_compras} ({pct_no_frecuentes}%) son de primera visita y {frecuentes_compras} ({pct_no_frecuentes}%) de visitantes recurrentes o con más de una visita."

    nombres = ["Recurrentes / +1 visita", "Primera visita"]
    valores = [frecuentes_compras, no_frecuentes_compras]

    return {
        "titulo": titulo,
        "resumen": resumen,
        "nombres": nombres,
        "valores": valores,
        "frecuentes": frecuentes_compras,
        "no_frecuentes": no_frecuentes_compras,
    }


def estadistica_pagina():
    compraron = 0
    no_compraron = 0

    idx = 0
    while idx < len(filas):
        fila = filas[idx]
        if es_compra(fila["compro"]):
            compraron = compraron + 1
        else:
            no_compraron = no_compraron + 1
        idx = idx + 1

    total_visitas = compraron + no_compraron
    if total_visitas > 0:
        pct_compran = round((compraron / total_visitas) * 100, 1)
        pct_no_compran = round((no_compraron / total_visitas) * 100, 1)
    else:
        pct_compran = 0.0
        pct_no_compran = 0.0

    titulo = f"{compraron:,} compran / {no_compraron:,} no"
    resumen = f"De {total_visitas:,} visitas totales, {compraron:,} ({pct_compran}%) compraron y {no_compraron:,} ({pct_no_compran}%) no compraron."

    nombres = ["Compran", "No compran"]
    valores = [compraron, no_compraron]

    return {
        "titulo": titulo,
        "resumen": resumen,
        "nombres": nombres,
        "valores": valores,
        "compraron": compraron,
        "no_compraron": no_compraron,
        "total_visitas": total_visitas,
    }