print("Sistema iniciado")

from grafo import estaciones
from algoritmo import a_estrella

# Mi funcion para listar en pantalla todas las estaciones que guardé en grafo.py
def mostrar_estaciones():
    print("\nLas estaciones disponibles son:\n")
    for estacion in estaciones:
        print(estacion)
        
        
# Este es el bloque donde llamo al Algoritmo A-Estrella usando los datos que me da el profe/usuario
def buscar_ruta():
    
    inicio = input("\n Estación de origen:").title()
    fin = input("Estación de destino:").title()
    trafico = input("Trafico (alto/medio/bajo): ").lower()
    horario = input("Horario (pico/normal): ").lower()
    
    # Valido que el usuario no ponga una estación inventada
    if inicio not in estaciones:
        print("Estación de origen no existe")
        return

    if fin not in estaciones:
        print("Estación de destino no existe")
        return
    
    # Llamo a mi IA Búsqueda y le paso la tarea de encontrar el mejor camino
    ruta, costo = a_estrella(
        inicio,
        fin, 
        trafico, 
        horario
        )
    
    # Por si acaso la IA no logro llegar (aunque mi grafo está muy bien conectado)
    if ruta is None:
        print("No se encuentra disponible la ruta ingresada")
        return
    
    print("\nLa mejor ruta encontrada es: \n")
    print(" -> ".join(ruta))
    print("El tiempo estimado de su viaje sera:", costo, "minutos")
    
# Esta es mi pequeña interfaz de menú para la consola
def menu():
        
    while True:
            
        print("\n ----SISTEMA INTELIGENTE PARA MEGABUS DE PEREIRA ---")
        print("1. Ver estaciones")
        print("2. Buscar mejor ruta")
        print("3. Salir")
        
        opcion = input("Seleccione la opción que desea: ").strip()
        
        if opcion == "1":
            mostrar_estaciones()
            
        elif opcion == "2":
            buscar_ruta()
            
        elif opcion == "3":
            print("\nSistema finalizado")
            break
        else:
            print("Opción no valida")
            
if __name__ == "__main__":    
    menu()