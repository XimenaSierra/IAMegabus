import heapq
from grafo import grafo, heuristica
from reglas import aplicar_reglas

# Este es el corazón del proyecto: El famoso algoritmo de Búsqueda A* (A-Estrella) que vimos en clase.
def a_estrella(inicio, fin, trafico, horario):
    
    # Uso una 'Cola de Prioridad' para ir sacando siempre el nodo que prometa llegar más rápido a la meta
    cola =[]
    heapq.heappush(cola, (heuristica[inicio], inicio))
    
    # Aquí voy guardando el costo acumulado de llegar a cada estación descubierta
    costos = {inicio: 0}
    
    # Guardo de dónde vengo para poder armar la ruta final al reversarla
    padres = {inicio: None}
    
    while cola:
        _, actual = heapq.heappop(cola)
        
        # Si llegamos a la meta, paro de buscar de una.
        if actual == fin:
            break
        
        # Exploro los vecinos (estaciones conectadas) de la estación en la que estoy
        for vecino in grafo[actual]:
            
            # G(n): Calculo el nuevo costo sumando el peso de moverme y le aplico mis reglas locas (tráfico/hora)
            costo_base = grafo[actual][vecino]
            nuevo_costo = costos[actual] + grafo[actual][vecino]
            nuevo_costo = aplicar_reglas(nuevo_costo, trafico, horario)
            
            # F(n) = G(n) + H(n). Si descubro una vía más rápida, la actualizo en mis registros
            if vecino not in costos or nuevo_costo < costos[vecino]:
                costos[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica[vecino]
                heapq.heappush(cola, (prioridad, vecino))
                padres[vecino] = actual
        
    # Validacion porsiaca: si no encontramos la meta, retorno nulos
    if fin not in padres:
            return None, None
            
    # Me armo la ruta devolviéndome desde la meta hasta el inicio guiándome por el historial de "padres"
    ruta = []
    nodo = fin
    
    while nodo is not None:
        ruta.append(nodo)
        nodo = padres[nodo]
        
    ruta.reverse()
    
    return ruta, costos[fin]