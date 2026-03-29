#Reglas lógicas tomadas apartir del trafico y el horario

def aplicar_trafico(tiempo, trafico):
    
    if trafico == "alto":
        tiempo += 5
    elif trafico == "medio":
        tiempo += 2
    return tiempo

def aplicar_horario(tiempo, horario):
    
    if horario == "pico":
        tiempo += 3
    return tiempo

def aplicar_reglas(tiempo, trafico, horario):
    
    tiempo = aplicar_trafico(tiempo, trafico)
    tiempo = aplicar_horario(tiempo, horario)
    
    return tiempo

