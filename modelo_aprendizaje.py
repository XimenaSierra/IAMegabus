import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import LabelEncoder
from grafo import estaciones  # Me traigo TODAS las estaciones que definí en mi grafo.py

def generar_dataset_viajes(num_registros=2000):
    """
    Acá me invento un montón de viajes falsos (Dataset sintético) simulando la vida real del bus.
    Lo programé para revolver todas las estaciones para que la IA se vea forzada a aprender todas las rutas posibles.
    """
    np.random.seed(42)  # Le meto una semilla para que los datos "aleatorios" siempre me den igual al probar
    
    origen_list = []
    destino_list = []
    tiempo_base_list = []
    
    # Armo combinaciones al azar para asegurar que el modelo se entrene con cada rincón de la ciudad
    for _ in range(num_registros):
        ori = np.random.choice(estaciones)
        dest = np.random.choice(estaciones)
        
        # Obvio, el origen y destino no pueden ser el mismo lugar, así que le puse este validador
        while dest == ori:
            dest = np.random.choice(estaciones)
            
        origen_list.append(ori)
        destino_list.append(dest)
        
        # Le pongo un tiempo base al azar inventado (ej: entre 4 y 30 minuticos)
        tiempo_base = np.random.randint(4, 30)
        tiempo_base_list.append(tiempo_base)
        
    # Mis Variables independientes (Lo que en la U llamamos Features o 'X')
    trafico = np.random.choice(["bajo", "medio", "alto"], num_registros, p=[0.4, 0.4, 0.2])
    horario = np.random.choice(["normal", "pico"], num_registros, p=[0.7, 0.3])
    clima = np.random.choice(["soleado", "lluvioso", "nublado"], num_registros, p=[0.5, 0.2, 0.3])
    
    # Mi Variable dependiente (Lo que llamamos Target o 'Y'). Aquí le meto mi propia lógica matemática
    tiempo_real = []
    for base, tr, hor, cl in zip(tiempo_base_list, trafico, horario, clima):
        t = base
        # Le castigo el tiempo si hay tráfico pesado
        if tr == "alto": t += 5
        elif tr == "medio": t += 2
        
        # Si estamos en hora pico, peor la cosa
        if hor == "pico": t += 3
        
        # Un poquito de lógica mía: si llueve obvio todo se pone más lento
        if cl == "lluvioso": t += 4
        
        # Le inyecto un 'ruido blanco' a la función (-1 a +2 min) para que los datos se vean más orgánicos y la IA aprenda mejor
        t += np.random.uniform(-1, 2)
        
        tiempo_real.append(round(max(1.0, t), 2))
        
    df = pd.DataFrame({
        "origen": origen_list,
        "destino": destino_list,
        "tiempo_base": tiempo_base_list,
        "trafico": trafico,
        "horario": horario,
        "clima": clima,
        "tiempo_real_minutos": tiempo_real
    })
    
    return df

def entrenar_modelo_tiempo(df):
    """
    Esta función es mi modelo de Machine Learning propiamente (Aprendizaje Supervisado).
    Aquí meto a la máquina a clase para que aprenda.
    """
    df_modelo = df.copy()
    encoders = {}
    
    # 1. FASE DE PREPROCESAMIENTO
    # A los modelos no les entra el texto, así que uso LabelEncoder de Scikit-Learn para convertir las palabritas a números
    le_estaciones = LabelEncoder()
    le_estaciones.fit(estaciones) # Me aseguro forzosamente de que conozca mis 8 estaciones base, por si acaso.
    
    df_modelo["origen"] = le_estaciones.transform(df_modelo["origen"])
    df_modelo["destino"] = le_estaciones.transform(df_modelo["destino"])
    encoders["origen"] = le_estaciones
    encoders["destino"] = le_estaciones
    
    # Y hago la misma conversión para mis otras variables descriptivas
    for col in ["trafico", "horario", "clima"]:
        le = LabelEncoder()
        df_modelo[col] = le.fit_transform(df_modelo[col])
        encoders[col] = le
        
    # Separo mi matriz en lo que necesito mirar (X) para adivinar el resultado (Y)
    X = df_modelo.drop("tiempo_real_minutos", axis=1)
    y = df_modelo["tiempo_real_minutos"]
    
    # 2. FASE DE SEPARACIÓN
    # Divido mis datos: Tomo 80% para entrenar la red, y guardo un 20% bajito llave para tomarle examen al final (test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. FASE DE ENTRENAMIENTO
    # Escogí usar RandomForest porque la verdad resuelve estos problemas de regresión que da miedo de lo rápido que lo hace.
    modelo = RandomForestRegressor(n_estimators=100, random_state=42)
    modelo.fit(X_train, y_train)
    
    return modelo, encoders

def normalizar_texto(texto):
    """
    Programé esto para curarme en salud y perdonarle la vida al usuario o profe
    si escribe todo feo, con mayúsculas revueltas o con tildes raras.
    """
    texto = texto.lower().strip()
    reemplazos = (("á", "a"), ("é", "e"), ("í", "i"), ("ó", "o"), ("ú", "u"))
    for a, b in reemplazos:
        texto = texto.replace(a, b)
    return texto

def buscar_estacion_flexible(nombre):
    """
    Esta función es mi orgullo: Intenta adivinar a la fuerza qué estación pretendía pedir el usuario,
    aunque la escriba mocha o separada.
    """
    busqueda = normalizar_texto(nombre).replace(" ", "")
    # Lo trato de buscar tal cual
    for est in estaciones:
        if normalizar_texto(est).replace(" ", "") == busqueda:
            return est
            
    # Si puso solo un pedazito de palabra (ej: 'cuba' en lugar de 'Cuba'), lo pillo acá
    for est in estaciones:
        if busqueda in normalizar_texto(est).replace(" ", ""):
            return est
            
    # Si ya puso algo loquísimo, lo devuelvo igual y dejo que el código estalle abajo en el catch
    return nombre

from algoritmo import a_estrella

def formatear_narrativa_ruta(ruta):
    # Esto nomás es para que la salida en pantalla suene súper humana y bonita explicando el paso a paso
    if not ruta:
        return "no encontré una ruta física disponible, revisa las conexiones."
    if len(ruta) == 1:
        return f"ya estás parado en tu destino parce, en {ruta[0]}."
    if len(ruta) == 2:
        return f"saliendo de la estación {ruta[0]} y llegamos de chorro a tu destino {ruta[-1]}."
        
    texto = f"primero pasamos por la estación {ruta[0]}"
    for i in range(1, len(ruta) - 1):
        if i == 1:
            texto += f", luego pasamos por {ruta[i]}"
        else:
            texto += f", despues por {ruta[i]}"
            
    texto += f" y finalmente llegamos a tu destino que es {ruta[-1]}"
    return texto

def prediccion_interactiva(modelo, encoders, dataset):
    # La interfaz de consola para nosotros los meros mortales
    print("\n" + "="*50)
    print(" MENÚ: IAMega Bus ")
    print("="*50)
    
    while True:
        print("\n(Escribe 'salir' en origen para terminar el programa)")
        
        # Pido los datos pasándolos de una vez por mi "limpiador de texto"
        origen_raw = input("1. Estación de Origen (Acepta espacios Ej: San Fernando): ")
        if normalizar_texto(origen_raw) == 'salir': break
        origen = buscar_estacion_flexible(origen_raw)
        
        destino_raw = input("2. Estación de Destino: ")
        if normalizar_texto(destino_raw) == 'salir': break
        destino = buscar_estacion_flexible(destino_raw)
        
        trafico = normalizar_texto(input("3. Tráfico (bajo, medio, alto): "))
        horario = normalizar_texto(input("4. Horario (normal, pico): "))
        clima = normalizar_texto(input("5. Clima (soleado, nublado, lluvioso): "))
        
        try:
            # MAGIA: Aquí combino mi código del Algoritmo A* (IA clásica) para sacar la ruta física...
            ruta_estaciones, _ = a_estrella(origen, destino, trafico, horario)
            texto_ruta = formatear_narrativa_ruta(ruta_estaciones)
            
            # Busco en mi historial simulado cuánto le puse a esa base
            filtro_tiempos = dataset[(dataset['origen'] == origen) & (dataset['destino'] == destino)]
            
            if not filtro_tiempos.empty:
                tiempo_base = filtro_tiempos['tiempo_base'].iloc[0]
            else:
                tiempo_base = 15  # Porsilas moscas
            
            # ¡Transformo las palabras a puros números con mis encoders guardados para dárselos de comer a la IA!
            consulta = pd.DataFrame({
                "origen": [encoders["origen"].transform([origen])[0]],
                "destino": [encoders["destino"].transform([destino])[0]],
                "tiempo_base": [tiempo_base],
                "trafico": [encoders["trafico"].transform([trafico])[0]],
                "horario": [encoders["horario"].transform([horario])[0]],
                "clima": [encoders["clima"].transform([clima])[0]]
            })
            
            # Y TACHÁN: Le pido al modelo que me adivine (prediga) el tiempo end-to-end con Machine Learning
            tiempo_estimado = modelo.predict(consulta)[0]
            
            # Lo convierto a un relojito visual para que se vea coqueto e intuitivo
            minutos = int(tiempo_estimado)
            segundos = int((tiempo_estimado - minutos) * 60)
            tiempo_formato = f"{minutos}:{segundos:02d}"
            
            print("\n" + "* "*25)
            print(f"IAMega Bus te ubica!")
            print(f"IAMega Bus ha validado la mejor ruta para ti, la cual es {texto_ruta}.")
            print(f"Teniendo en cuenta que el tráfico está {trafico} y el clima {clima}, el trayecto total proyectado es de {tiempo_formato} minutos.")
            print("* "*25)
            
        except ValueError as e:
            # Este manjar de error salta si te pones creativo e inventas una estación como 'Bogotá'
            print(f"\n❌ Ups. Parece que escribiste una estación que no pertenece al Sistema Megabús.")
            print(f"Estaciones Válidas: {', '.join(estaciones)}")

if __name__ == "__main__":
    # Arranco creando todo en memoria viva para simular que mi empresa procesa datos reales
    print("Entrenando mi cerebro de IA y leyendo los viajes posibles...")
    dataset = generar_dataset_viajes(3000)
    dataset.to_csv("datos_historicos_viajes.csv", index=False)
    
    # Mando a entrenar el modelo en segundo plano antes de pintar la pantalla
    modelo_viajes, codificadores = entrenar_modelo_tiempo(dataset)
    
    # Lanzo el ciclo While True del menú
    prediccion_interactiva(modelo_viajes, codificadores, dataset)
