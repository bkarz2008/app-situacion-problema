# logica.py: los cálculos y los textos de tu app.
# La app muestra lo que guardes en las variables de este archivo.
# No necesitas cambiar app.py.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================
# Verifica que el nombre coincida con tu archivo en bases_de_datos
ARCHIVO = "empleo_ingresos_juarez.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================

nombre_app = "Decisiones de empleo e ingresos"
descripcion_app = "Compara ingresos en manufactura, otros sectores y ciudades para tomar una decisión laboral."

persona = "Mujer joven (25 años) en Ciudad Juárez"
quien_es = (
    "Tiene 25 años, vive en Ciudad Juárez, cuenta con nivel escolar Licenciatura, "
    "tiene empleo formal con IMSS en el sector manufactura y gana $17,200 al mes."
)
decision = (
    "Decidir si quedarse en su empleo actual de manufactura en Juárez o cambiar "
    "de sector o de ciudad para mejorar su ingreso mensual."
)


# ==============================================================
# FUNCIONES AUXILIARES GENERALES (CICLOS, CONDICIONALES, LISTAS)
# ==============================================================

def limpiar_texto(valor):
    if valor is None:
        return ""
    texto = str(valor).strip().lower()
    return texto


def obtener_ingreso(fila):
    # Cambia "ingreso_mensual" si en tu CSV la columna tiene otro nombre
    posibles_claves = ["ingreso_mensual", "ingreso", "salario", "sueldo"]
    for clave in posibles_claves:
        if clave in fila:
            try:
                return float(str(fila[clave]).replace("$", "").replace(",", "").strip())
            except ValueError:
                return 0.0
    return 0.0


def obtener_campo(fila, posibles_claves):
    for clave in posibles_claves:
        if clave in fila:
            return limpiar_texto(fila[clave])
    return ""


def calcular_promedio(numeros):
    if len(numeros) == 0:
        return 0.0
    suma = 0.0
    for n in numeros:
        suma += n
    return suma / len(numeros)


def filtrar_registros(lista_filas, ciudad_objetivo="", sector_objetivo="", escolaridad_objetivo="", formal_objetivo=""):
    resultado = []
    for fila in lista_filas:
        ciudad = obtener_campo(fila, ["ciudad", "municipio", "ubicacion"])
        sector = obtener_campo(fila, ["sector", "rama", "actividad"])
        escolaridad = obtener_campo(fila, ["nivel_escolar", "escolaridad", "educacion"])
        formal = obtener_campo(fila, ["tipo_empleo", "formalidad", "condicion_laboral", "imss"])
        ingreso = obtener_ingreso(fila)

        if ingreso <= 0:
            continue

        if ciudad_objetivo != "" and ciudad_objetivo not in ciudad:
            continue

        if sector_objetivo != "" and sector_objetivo not in sector:
            continue

        if escolaridad_objetivo != "" and escolaridad_objetivo not in escolaridad:
            continue

        # Comparación exacta para que "formal" no atrape "informal"
        if formal_objetivo != "" and formal != formal_objetivo:
            continue

        resultado.append(fila)

    return resultado


def lista_ingresos(lista_filas):
    ingresos = []
    for fila in lista_filas:
        monto = obtener_ingreso(fila)
        if monto > 0:
            ingresos.append(monto)
    return ingresos


# ==============================================================
# PREGUNTA 1
# ==============================================================

pregunta_1 = "¿Tu sueldo ($17,200) está por debajo o por encima del ingreso promedio en manufactura en Juárez con tu perfil?"

sueldo_actual = 17200.0


def calcular_respuesta_1():
    filtrados = filtrar_registros(
        filas,
        ciudad_objetivo="juárez",
        sector_objetivo="manufactura",
        escolaridad_objetivo="licenciatura",
        formal_objetivo="formal"
    )
    ingresos = lista_ingresos(filtrados)
    promedio = calcular_promedio(ingresos)

    if promedio == 0:
        return "No se encontraron registros suficientes con ese filtro para calcular el promedio."

    diferencia = sueldo_actual - promedio
    if sueldo_actual > promedio:
        estado = "POR ENCIMA"
    elif sueldo_actual < promedio:
        estado = "POR DEBAJO"
    else:
        estado = "IGUAL"

    return (
        f"Tu sueldo actual de ${sueldo_actual:,.2f} está {estado} del promedio del grupo "
        f"(${promedio:,.2f} al mes, con {len(ingresos)} registros). "
        f"Diferencia respecto al promedio: ${diferencia:,.2f}."
    )


respuesta_1 = calcular_respuesta_1()

titulo_grafica_1 = "Comparación: Tu sueldo vs. promedio en manufactura formal en Juárez"
opciones_grafica_1 = ["Tu sueldo actual", "Promedio del grupo"]


def calcular_valores_grafica_1(opciones):
    filtrados = filtrar_registros(
        filas,
        ciudad_objetivo="juárez",
        sector_objetivo="manufactura",
        escolaridad_objetivo="licenciatura",
        formal_objetivo="formal"
    )
    promedio = round(calcular_promedio(lista_ingresos(filtrados)), 2)

    valores = []
    for opcion in opciones:
        if opcion == "Tu sueldo actual":
            valores.append(sueldo_actual)
        elif opcion == "Promedio del grupo":
            valores.append(promedio)
        else:
            valores.append(0)
    return valores


valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

pasos_1 = [
    "Se recorrieron las filas de la base de datos y se filtraron las de Juárez, sector manufactura, nivel Licenciatura y empleo formal.",
    "Se extrajeron los ingresos mensuales válidos en una lista y se sumaron con un ciclo.",
    "Se dividió la suma entre el total de registros del grupo para obtener el promedio y se comparó con $17,200."
]


# ==============================================================
# PREGUNTA 2
# ==============================================================

pregunta_2 = "¿En qué sector en Juárez conviene más trabajar con empleo formal y nivel Licenciatura según el ingreso mensual?"


def obtener_sectores_juarez_formal_uni():
    base = filtrar_registros(
        filas,
        ciudad_objetivo="juárez",
        escolaridad_objetivo="licenciatura",
        formal_objetivo="formal"
    )
    sectores = []
    for fila in base:
        sec = obtener_campo(fila, ["sector", "rama", "actividad"])
        if sec != "" and sec not in sectores:
            sectores.append(sec)
    return sectores


def calcular_respuesta_2():
    sectores = obtener_sectores_juarez_formal_uni()
    mejor_sector = ""
    mejor_promedio = 0.0
    mejor_cantidad = 0

    for sec in sectores:
        grupo = filtrar_registros(
            filas,
            ciudad_objetivo="juárez",
            sector_objetivo=sec,
            escolaridad_objetivo="licenciatura",
            formal_objetivo="formal"
        )
        prom = calcular_promedio(lista_ingresos(grupo))
        if prom > mejor_promedio:
            mejor_promedio = prom
            mejor_sector = sec
            mejor_cantidad = len(grupo)

    if mejor_sector == "":
        return "No hay suficientes datos por sector en Juárez para comparar."

    return (
        f"El sector con mayor ingreso promedio en Juárez (empleo formal y nivel Licenciatura) "
        f"es '{mejor_sector}' con ${mejor_promedio:,.2f} al mes ({mejor_cantidad} registros)."
    )


respuesta_2 = calcular_respuesta_2()

titulo_grafica_2 = "Ingreso mensual promedio por sector en Juárez (formal + Licenciatura)"
opciones_grafica_2 = obtener_sectores_juarez_formal_uni()


def calcular_valores_grafica_2(opciones):
    valores = []
    for sec in opciones:
        grupo = filtrar_registros(
            filas,
            ciudad_objetivo="juárez",
            sector_objetivo=sec,
            escolaridad_objetivo="licenciatura",
            formal_objetivo="formal"
        )
        prom = round(calcular_promedio(lista_ingresos(grupo)), 2)
        valores.append(prom)
    return valores


valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

pasos_2 = [
    "Se filtraron los registros de Juárez con empleo formal y nivel Licenciatura.",
    "Se juntaron los distintos sectores en una lista sin repetir y se calculó el ingreso promedio de cada uno.",
    "Se compararon los promedios con condicionales para identificar el sector con mayor ingreso promedio."
]


# ==============================================================
# PREGUNTA 3
# ==============================================================

pregunta_3 = "¿Cambiar de ciudad (Juárez, Chihuahua o Monterrey) en manufactura formal con nivel Licenciatura mejora el ingreso mensual?"


def calcular_respuesta_3():
    ciudades = ["juárez", "chihuahua", "monterrey"]
    promedios = {}

    for c in ciudades:
        grupo = filtrar_registros(
            filas,
            ciudad_objetivo=c,
            sector_objetivo="manufactura",
            escolaridad_objetivo="licenciatura",
            formal_objetivo="formal"
        )
        promedios[c] = calcular_promedio(lista_ingresos(grupo))

    prom_juarez = promedios["juárez"]
    texto_resumen = []

    for c in ciudades:
        p = promedios[c]
        diff = p - prom_juarez
        texto_resumen.append(f"{c.capitalize()}: ${p:,.2f} (dif. vs Juárez: ${diff:+,.2f})")

    return " | ".join(texto_resumen)


respuesta_3 = calcular_respuesta_3()

titulo_grafica_3 = "Ingreso promedio en manufactura formal y Licenciatura por ciudad"
opciones_grafica_3 = ["Juárez", "Chihuahua", "Monterrey"]


def calcular_valores_grafica_3(opciones):
    valores = []
    for op in opciones:
        clave_ciudad = limpiar_texto(op)
        if "ju" in clave_ciudad:
            c_filtro = "juárez"
        elif "chih" in clave_ciudad:
            c_filtro = "chihuahua"
        elif "mont" in clave_ciudad:
            c_filtro = "monterrey"
        else:
            c_filtro = clave_ciudad

        grupo = filtrar_registros(
            filas,
            ciudad_objetivo=c_filtro,
            sector_objetivo="manufactura",
            escolaridad_objetivo="licenciatura",
            formal_objetivo="formal"
        )
        prom = round(calcular_promedio(lista_ingresos(grupo)), 2)
        valores.append(prom)
    return valores


valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

pasos_3 = [
    "Se filtraron los registros de manufactura formal con nivel Licenciatura para Juárez, Chihuahua y Monterrey.",
    "Se calculó el ingreso mensual promedio de cada ciudad usando ciclos y listas.",
    "Se comparó el promedio de cada ciudad contra el promedio de Juárez para ver si mejora."
]
