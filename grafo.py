# Aquí defino mis Nodos o hechos base. Esta es la lista que creé con las estaciones principales del Megabús de Pereira.

estaciones = [
    "Cuba",
    "SanFernando",
    "TorresSanMateo",
    "Viajero",
    "ParqueOlaya",
    "Viaducto",
    "Dosquebradas",
    "Aeropuerto"
]

# Lo de abajo son las "Aristas" o relaciones que conectan los nodos de mi red.
# Puse el costo o tiempo base en minutos que calculé que tarda el bus en moverse de una estación a la siguiente.

grafo = {
    "Cuba": {
        "SanFernando": 4
        },
    
    "SanFernando": {
        "Cuba": 4, 
        "TorresSanMateo": 3
        },
    
    "TorresSanMateo": {
        "SanFernando": 3, 
        "Viajero": 2
        },
    
    "Viajero": {
        "TorresSanMateo": 2, 
        "ParqueOlaya": 4, 
        "Aeropuerto": 8
        },
    
    "ParqueOlaya": {
        "Viajero": 4,
        "Viaducto": 3
    },
    
    "Viaducto": {
        "ParqueOlaya": 3, 
        "Dosquebradas": 5
        },
    
    "Dosquebradas": {
        "Viaducto": 5
        },
    
    "Aeropuerto": {
        "Viajero": 8
        }
    }

# Esta es mi tabla Heurística. La uso para darle "una pista" al buscador sobre cuánto falta para llegar a la meta.
# Decidí usar como referencia la distancia estimada hasta la estación Aeropuerto.

heuristica = {
    "Cuba": 12,
    "SanFernando": 10,
    "TorresSanMateo": 8,
    "Viajero": 6,
    "ParqueOlaya": 4,
    "Viaducto": 3, 
    "Dosquebradas": 2,
    "Aeropuerto": 0   
}
