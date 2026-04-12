# Lista de estaciones del sistema Megabús extraídas del modelo y dataset
estaciones = [
    "Cuba",
    "Viajero",
    "SanFernando",
    "TorresSanMateo",
    "Aeropuerto",
    "ParqueOlaya",
    "Viaducto",
    "Dosquebradas"
]

# Grafo que representa las conexiones físicas entre estaciones y el tiempo de viaje en minutos
grafo = {
    "Cuba": {"Viajero": 10, "SanFernando": 15, "TorresSanMateo": 20},
    "Viajero": {"Cuba": 10, "Aeropuerto": 15, "Viaducto": 25},
    "SanFernando": {"Cuba": 15, "TorresSanMateo": 5, "ParqueOlaya": 10},
    "TorresSanMateo": {"Cuba": 20, "SanFernando": 5, "Dosquebradas": 15},
    "Aeropuerto": {"Viajero": 15, "ParqueOlaya": 20},
    "ParqueOlaya": {"SanFernando": 10, "Aeropuerto": 20, "Viaducto": 8},
    "Viaducto": {"Viajero": 25, "ParqueOlaya": 8, "Dosquebradas": 5},
    "Dosquebradas": {"TorresSanMateo": 15, "Viaducto": 5}
}

# Heurística: Distancia estimada al destino final (simplificada)
heuristica = {
    "Cuba": 30,
    "Viajero": 25,
    "SanFernando": 20,
    "TorresSanMateo": 15,
    "Aeropuerto": 20,
    "ParqueOlaya": 10,
    "Viaducto": 5,
    "Dosquebradas": 0
}
