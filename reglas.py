def aplicar_reglas(costo_base, trafico, horario, clima="soleado"):
    """
    Aplica reglas que modifican el tiempo de viaje de la ruta basado en reglas de nuestro dataset.
    """
    costo_final = costo_base
    
    # Impacto del tráfico
    if trafico == "alto":
        costo_final += 5
    elif trafico == "medio":
        costo_final += 2
        
    # Impacto del horario
    if horario == "pico":
        costo_final += 3
        
    # Impacto del clima (alineado con modelo_aprendizaje.py)
    if clima == "lluvioso":
        costo_final += 4
        
    return costo_final
