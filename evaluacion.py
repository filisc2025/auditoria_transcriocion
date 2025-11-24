def analizar_conversacion_archivo(nombre_archivo):
    with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
        texto = archivo.read()
    return analizar_conversacion_texto(texto)


def analizar_conversacion_texto(texto):
    # Convertir todo a minúsculas para análisis
    texto = texto.lower()

    respuestas = {}

    # 1. Saludo
    saludo_claves = ["buenos días", "buenas tardes", "buenas noches", "hola", "saludos"]
    saludo_detectado = any(p in texto for p in saludo_claves)
    respuestas["¿El agente saludó correctamente al cliente?"] = "Sí" if saludo_detectado else "No"

    # 2. Nombre del cliente
    nombre_claves = ["señor", "señora", "don", "doña", "carlos"]
    nombre_detectado = any(p in texto for p in nombre_claves)
    respuestas["¿El agente mencionó el nombre del cliente?"] = "Sí" if nombre_detectado else "No"

    # 3. Solución concreta
    solucion_claves = ["le enviaremos", "incluye", "enviamos el chip", "usted puede", "garantía", "cancelar sin costo"]
    solucion_detectada = any(p in texto for p in solucion_claves)
    respuestas["¿El agente ofreció una solución concreta?"] = "Sí" if solucion_detectada else "No"

    # 4. ¿Fue una venta?
    venta_claves = ["plan", "tarifa", "beneficio", "portabilidad", "chip", "mensuales"]
    venta_detectada = any(p in texto for p in venta_claves)
    respuestas["¿Fue una venta?"] = "Sí" if venta_detectada else "No"

    # 5. Justificación general
    justificacion = []
    justificacion.append("El agente saludó correctamente." if saludo_detectado else "No hubo un saludo al inicio.")
    justificacion.append("Se mencionó el nombre del cliente." if nombre_detectado else "No se mencionó el nombre del cliente.")
    justificacion.append("Se ofreció una solución concreta." if solucion_detectada else "No se ofreció una solución concreta.")
    justificacion.append("Se realizó una venta." if venta_detectada else "No se realizó una venta.")

    return respuestas, " ".join(justificacion)

archivo = "transcripcion.txt"
respuestas, justificacion = analizar_conversacion_archivo(archivo)

for pregunta, respuesta in respuestas.items():
    print(f"{pregunta}: {respuesta}")

print(f"5. Justificación general: {justificacion}")
