import pandas as pd
import numpy as np

# 1. Cargar el dataset usando pandas desde la ruta proporcionada en Windows
ruta_archivo = "living (6).csv"

try:
    # Leemos el archivo CSV
    df = pd.read_csv(ruta_archivo)

    # 2. Limpiar los datos
    # Verificamos si existe la columna "Unnamed: 0" y la eliminamos si es así
    if 'Unnamed: 0' in df.columns:
        df = df.drop(columns=['Unnamed: 0'])

    # 3. Realizar una revisión inicial

    # Obtenemos el número de filas (0) y columnas (1) del dataframe
    num_filas = df.shape[0]
    num_columnas = df.shape[1]

    # Calculamos el costo de vida promedio usando la función mean() de numpy
    # Aseguramos que los valores sean procesados como tipo numérico
    costo_promedio = np.mean(df['Cost of living, 2017'])

    # Encontramos los índices de los valores máximo y mínimo usando numpy
    idx_max_costo = np.argmax(df['Cost of living, 2017'].values)
    idx_min_costo = np.argmin(df['Cost of living, 2017'].values)

    # Usamos los índices para obtener el nombre del país y su costo
    pais_mas_alto = df['Countries'].iloc[idx_max_costo]
    costo_mas_alto = df['Cost of living, 2017'].iloc[idx_max_costo]

    pais_mas_bajo = df['Countries'].iloc[idx_min_costo]
    costo_mas_bajo = df['Cost of living, 2017'].iloc[idx_min_costo]

    # Obtenemos los datos específicos de Peru
    # Filtramos la fila donde la columna 'Countries' sea exactamente 'Peru'
    datos_peru = df[df['Countries'] == 'Peru']

    if not datos_peru.empty:
        # Extraemos el costo y el ranking si el país fue encontrado
        costo_peru = datos_peru['Cost of living, 2017'].iloc[0]
        ranking_peru = datos_peru['Global rank'].iloc[0]
    else:
        costo_peru = "No encontrado"
        ranking_peru = "No encontrado"

    # Imprimimos los resultados de la revisión inicial en consola
    print("="*50)
    print(" REVISION INICIAL DEL DATASET ".center(50, "="))
    print("="*50)
    print(f"Numero total de filas:    {num_filas}")
    print(f"Numero total de columnas: {num_columnas}")
    print(f"Costo de vida promedio:   {costo_promedio:.2f}")
    print(
        f"Pais mas costoso:         {pais_mas_alto} (Costo: {costo_mas_alto})")
    print(
        f"Pais mas economico:       {pais_mas_bajo} (Costo: {costo_mas_bajo})")
    print(f"Costo de vida en Peru:    {costo_peru}")
    print(f"Ranking global de Peru:   {ranking_peru}")
    print("\n")

    # 4. Mostrar resultados para analizar

    # Ordenamos el DataFrame de mayor a menor usando sort_values
    df_ordenado_desc = df.sort_values(
        by='Cost of living, 2017', ascending=False)
    # Ordenamos de menor a mayor
    df_ordenado_asc = df.sort_values(by='Cost of living, 2017', ascending=True)

    print("="*50)
    print(" TOP 10 PAISES CON MAYOR COSTO DE VIDA ".center(50))
    print("="*50)
    # Seleccionamos las columnas útiles y obtenemos las primeras 10 filas
    top_10_altos = df_ordenado_desc[[
        'Countries', 'Cost of living, 2017', 'Global rank']].head(10)
    # Mostramos sin el índice por defecto para que sea más limpio
    print(top_10_altos.to_string(index=False))
    print("\n")

    print("="*50)
    print(" TOP 10 PAISES CON MENOR COSTO DE VIDA ".center(50))
    print("="*50)
    top_10_bajos = df_ordenado_asc[[
        'Countries', 'Cost of living, 2017', 'Global rank']].head(10)
    print(top_10_bajos.to_string(index=False))
    print("\n")

    print("="*50)
    print(" COSTO DE VIDA EN AMERICA ".center(50))
    print("="*50)
    # Filtramos para obtener solo los países del continente 'America'
    paises_america = df[df['Continent'] == 'America']

    if not paises_america.empty:
        # Los ordenamos de mayor a menor costo de vida
        paises_america_ordenados = paises_america.sort_values(
            by='Cost of living, 2017', ascending=False)
        print(paises_america_ordenados[[
              'Countries', 'Cost of living, 2017', 'Global rank']].to_string(index=False))
    else:
        print("No se encontraron paises que pertenezcan al continente 'America'.")

    import matplotlib.pyplot as plt

    plt.figure()
    plt.barh(top_10_altos['Countries'], top_10_altos['Cost of living, 2017'])
    plt.gca().invert_yaxis()
    plt.title("Top 10 países con mayor costo de vida")
    plt.xlabel("Cost of living, 2017")
    plt.ylabel("Countries")
    plt.show()

    plt.figure()
    plt.barh(top_10_bajos['Countries'], top_10_bajos['Cost of living, 2017'])
    plt.gca().invert_yaxis()
    plt.title("Top 10 países con menor costo de vida")
    plt.xlabel("Cost of living, 2017")
    plt.ylabel("Countries")
    plt.show()

    if not paises_america.empty:
        plt.figure()
        plt.bar(paises_america_ordenados['Countries'], paises_america_ordenados['Cost of living, 2017'])
        plt.title("Costo de vida en países de América")
        plt.xlabel("Countries")
        plt.ylabel("Cost of living, 2017")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()

except FileNotFoundError:
    print(
        f"Error: No se ha podido encontrar el dataset en la ruta:\n{ruta_archivo}")
    print("Asegúrate de que el archivo 'living (6).csv' exista en tu Escritorio.")
except Exception as error_general:
    print(
        f"Ha ocurrido un error inesperado durante la ejecución: {error_general}")
