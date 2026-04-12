import heapq
from grafo import grafo, heuristica
from reglas import aplicar_reglas

def a_estrella(inicio, fin, trafico, horario):
    
    cola =[]
    heapq.heappush(cola, (heuristica[inicio], inicio))
    
    costos = {inicio: 0}
    padres = {inicio: None}
    
    while cola:
        _, actual = heapq.heappop(cola)
        
        if actual == fin:
            break
        
        for vecino in grafo[actual]:
            
            costo_base = grafo[actual][vecino]
            nuevo_costo = costos[actual] + grafo[actual][vecino]
            nuevo_costo = aplicar_reglas(nuevo_costo, trafico, horario)
            
            if vecino not in costos or nuevo_costo < costos[vecino]:
                costos[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica[vecino]
                heapq.heappush(cola, (prioridad, vecino))
                padres[vecino] = actual
        
    if fin not in padres:
            return None, None
            
    ruta = []
    nodo = fin
    
    while nodo is not None:
        ruta.append(nodo)
        nodo = padres[nodo]
        
    ruta.reverse()
    
    return ruta, costos[fin]