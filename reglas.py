# En este archivo armé un pequeño "Sistema Basado en Reglas". 
# La idea es que modifique dinámicamente el tiempo del viaje basándose en reglas rústicas de tráfico y hora.

def aplicar_trafico(tiempo, trafico):
    # Si detecto que hay mucho trancón, le sumo 5 minutos de castigo al viaje.
    if trafico == "alto":
        tiempo += 5
    elif trafico == "medio":
        tiempo += 2
    return tiempo

def aplicar_horario(tiempo, horario):
    # En hora pico suele subir un pelín más el tiempo de espera y el flujo, así que le agrego 3 minuticos.
    if horario == "pico":
        tiempo += 3
    return tiempo

def aplicar_reglas(tiempo, trafico, horario):
    # Aquí unifico las dos lógicas de arriba y retorno mi nuevo tiempo estimado.
    tiempo = aplicar_trafico(tiempo, trafico)
    tiempo = aplicar_horario(tiempo, horario)
    
    return tiempo
