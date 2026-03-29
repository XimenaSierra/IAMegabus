# Nodos y hechos: Estaciones del Megabus de Pereira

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

#Relaciones: Conexiones entre las estaciones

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

# Hechos: Distancia existente entre las estaciones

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

