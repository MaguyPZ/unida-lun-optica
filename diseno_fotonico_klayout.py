# -*- coding: utf-8 -*-
"""
OptiLUN: Generador de Máscaras Litográficas GDSII para Cristales Lógicos Fotónicos
Diseñado para KLayout (API pya) y ejecución standalone.
Genera el archivo "OptiLUN_Layout.gds" con las celdas MZI (XOR), Combinador (OR) y Acoplador Direccional (AND).
"""

import math
import os

try:
    # Si se ejecuta dentro de la consola de KLayout
    import pya
except ImportError:
    # Si se ejecuta de forma externa en terminal mediante python
    print("[INFO] KLayout no detectado como entorno de ejecución. Usando librería standalone 'klayout'.")
    print("[INFO] Si falla, ejecuta: pip install klayout")
    import klayout.db as pya

def crear_s_bend(x0, y0, x1, y1, steps=40):
    """
    Genera una lista de puntos DPoint que aproximan una curva S-bend sinusoidal
    para minimizar las pérdidas por radiación en transiciones de guías de onda.
    """
    puntos = []
    dx = x1 - x0
    dy = y1 - y0
    for i in range(steps + 1):
        t = i / steps
        # Interpolación cosenoidal para formar la curva suave
        curr_x = x0 + dx * t
        curr_y = y0 + dy * (1 - math.cos(math.pi * t)) / 2
        puntos.append(pya.DPoint(curr_x, curr_y))
    return puntos

def dibujar_guia_ruta(cell, layer, dpoints, width_um, dbu):
    """
    Dibuja una guía de onda física en la celda dada insertando un Path GDSII
    basado en un arreglo de puntos flotantes (micrómetros).
    """
    dpath = pya.DPath(dpoints, width_um)
    # Convierte la ruta de punto flotante a coordenadas enteras de la base de datos (dbu)
    path = dpath.to_itype(dbu)
    cell.shapes(layer).insert(path)

def generar_mzi_xor(layout, layer, dbu, w_um=0.5):
    """
    Dibuja un Interferómetro Mach-Zehnder (MZI) correspondiente a la compuerta XOR.
    Consiste en: Entrada -> Splitter en Y -> Brazos paralelos -> Combinador en Y -> Salida.
    """
    cell = layout.create_cell("MZI_XOR")
    
    # 1. Entrada común
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-100, 0), pya.DPoint(-60, 0)], w_um, dbu)
    
    # 2. Ramificación (Splitter Y) hacia los brazos superior e inferior
    brazo_sup_split = crear_s_bend(-60, 0, -30, 15)
    brazo_inf_split = crear_s_bend(-60, 0, -30, -15)
    dibujar_guia_ruta(cell, layer, brazo_sup_split, w_um, dbu)
    dibujar_guia_ruta(cell, layer, brazo_inf_split, w_um, dbu)
    
    # 3. Brazos activos de modulación paralelos (Fase A y Fase B)
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-30, 15), pya.DPoint(30, 15)], w_um, dbu)
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-30, -15), pya.DPoint(30, -15)], w_um, dbu)
    
    # 4. Recombinación (Combinador Y)
    brazo_sup_merge = crear_s_bend(30, 15, 60, 0)
    brazo_inf_merge = crear_s_bend(30, -15, 60, 0)
    dibujar_guia_ruta(cell, layer, brazo_sup_merge, w_um, dbu)
    dibujar_guia_ruta(cell, layer, brazo_inf_merge, w_um, dbu)
    
    # 5. Salida común
    dibujar_guia_ruta(cell, layer, [pya.DPoint(60, 0), pya.DPoint(100, 0)], w_um, dbu)
    
    print("[SUCCESS] Celda MZI_XOR creada con éxito.")

def generar_combinador_or(layout, layer, dbu, w_um=0.5):
    """
    Dibuja un combinador simple en Y para la compuerta OR óptica pasiva.
    """
    cell = layout.create_cell("Y_COMBINER_OR")
    
    # Entradas independientes A y B separadas por 40um
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-100, 20), pya.DPoint(-60, 20)], w_um, dbu)
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-100, -20), pya.DPoint(-60, -20)], w_um, dbu)
    
    # Curvas S-bend que convergen en el centro
    camino_a = crear_s_bend(-60, 20, -20, 0)
    camino_b = crear_s_bend(-60, -20, -20, 0)
    dibujar_guia_ruta(cell, layer, camino_a, w_um, dbu)
    dibujar_guia_ruta(cell, layer, camino_b, w_um, dbu)
    
    # Salida única combinada
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-20, 0), pya.DPoint(100, 0)], w_um, dbu)
    
    print("[SUCCESS] Celda Y_COMBINER_OR creada con éxito.")

def generar_acoplador_and(layout, layer, dbu, w_um=0.5):
    """
    Dibuja un acoplador direccional de guía de onda cercana (300 nm de gap)
    donde los campos evanescentes interactúan para compuertas no lineales AND.
    """
    cell = layout.create_cell("COUPLER_AND")
    
    # Entradas A y B separadas por 20um
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-100, 10), pya.DPoint(-60, 10)], w_um, dbu)
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-100, -10), pya.DPoint(-60, -10)], w_um, dbu)
    
    # S-bends que acercan las guías a una separación microscópica (gap = 300 nm)
    # Ancho de guía = 0.5 um, separación entre centros = 0.8 um (gap = 0.8 - 0.5 = 0.3 um)
    dibujar_guia_ruta(cell, layer, crear_s_bend(-60, 10, -25, 0.4), w_um, dbu)
    dibujar_guia_ruta(cell, layer, crear_s_bend(-60, -10, -25, -0.4), w_um, dbu)
    
    # Región de acoplamiento de interacción evanescent/no lineal (50 um de largo)
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-25, 0.4), pya.DPoint(25, 0.4)], w_um, dbu)
    dibujar_guia_ruta(cell, layer, [pya.DPoint(-25, -0.4), pya.DPoint(25, -0.4)], w_um, dbu)
    
    # S-bends que vuelven a separar las guías
    dibujar_guia_ruta(cell, layer, crear_s_bend(25, 0.4, 60, 10), w_um, dbu)
    dibujar_guia_ruta(cell, layer, crear_s_bend(25, -0.4, 60, -10), w_um, dbu)
    
    # Salidas independientes
    dibujar_guia_ruta(cell, layer, [pya.DPoint(60, 10), pya.DPoint(100, 10)], w_um, dbu)
    dibujar_guia_ruta(cell, layer, [pya.DPoint(60, -10), pya.DPoint(100, -10)], w_um, dbu)
    
    print("[SUCCESS] Celda COUPLER_AND creada con éxito.")

def main():
    print("[START] Inicializando entorno de diseño fotónico en GDSII...")
    
    # Crear contenedor de Layout
    layout = pya.Layout()
    dbu = layout.dbu
    
    # Crear capa GDSII: Capa 1, Datatype 0 (Usual para definición de núcleo de silicio)
    layer_silicon = layout.insert_layer(pya.LayerInfo(1, 0))
    
    # Generar las celdas ópticas lógicas
    generar_mzi_xor(layout, layer_silicon, dbu)
    generar_combinador_or(layout, layer_silicon, dbu)
    generar_acoplador_and(layout, layer_silicon, dbu)
    
    # Exportar máscara en formato GDSII
    nombre_archivo = "OptiLUN_Layout.gds"
    layout.write(nombre_archivo)
    
    ruta_completa = os.path.abspath(nombre_archivo)
    print(f"\n[COMPLETE] Máscara litográfica grabada correctamente en:\n{ruta_completa}")
    print("\nPara visualizar el archivo:")
    print("1. Abre KLayout (Interfaz de usuario).")
    print("2. Abre el archivo GDS recién creado.")
    print("3. Selecciona la celda deseada en la lista lateral para visualizar sus guías de onda.")

if __name__ == "__main__":
    main()
