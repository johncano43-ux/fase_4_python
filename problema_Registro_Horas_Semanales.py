"""
Nombre del estudiante: John Eyder Cano Chavez
Curso: Fundamentos de Programación
Fase 5 - Evaluación Final POA
Problema 5: Registro de horas semanales
"""

# 1. Definir la matriz de datos
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_horas = [
    ["Carlos", 8, 8, 8, 8, 8],   # Total: 40 (Horario Estándar)
    ["Nissi", 9, 9, 8, 8, 8],    # Total: 42 (Sobretiempo)
    ["Andrés", 8, 8, 8, 4, 0],   # Total: 28 (Horario Estándar)
    ["Laura", 10, 10, 10, 10, 5] # Total: 45 (Sobretiempo)
]

# 2. Crear el módulo (función) para procesar la matriz
def evaluar_jornadas(matriz):
    """
    Calcula el total de horas trabajadas por cada recurso y clasifica
    su jornada según el umbral de 40 horas.
    """
    print("--- REPORTE SEMANAL DE HORAS ---")
    print("-" * 50)
    
    # Recorrer cada fila (recurso) de la matriz
    for recurso in matriz:
        # El índice 0 siempre es el nombre
        nombre = recurso[0]
        
        # Los índices del 1 en adelante son las horas numéricas.
        # En Python, recurso[1:] extrae todos los números desde la posición 1 hasta el final.
        horas_diarias = recurso[1:]
        
        # Calcular la suma total de horas
        total_horas = sum(horas_diarias)
        
        # Aplicar la lógica de negocio
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar"
            
        # Imprimir la salida solicitada
        print(f"Recurso: {nombre}")
        print(f"Total horas semanales: {total_horas}")
        print(f"Clasificación: {clasificacion}")
        print("-" * 50)

# 3. Llamar a la función pasándole nuestra matriz
evaluar_jornadas(matriz_horas)