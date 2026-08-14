# -*- coding: utf-8 -*-
"""
OptiLUN: Simulador de Propagación Electromagnética FDTD usando MIT MEEP
Simula la propagación de un haz de luz de 1550nm a través de un divisor óptico MZI.
Requisitos: 
  1. Instalar MEEP: conda install -c conda-forge pymeep
  2. Ejecutar: python3 simulacion_meep.py
"""

import math
import numpy as np

try:
    import meep as mp
except ImportError:
    print("[WARNING] PyMEEP no está instalado en este entorno de Python.")
    print("Para instalarlo de forma recomendada, usa Anaconda/Miniconda:")
    print("  conda install -c conda-forge pymeep")
    print("O visita: https://meep.readthedocs.io/en/latest/Python_Tutorial/")
    # Inicialización ficticia para evitar errores de compilación estática
    mp = None

def correr_simulacion():
    if mp is None:
        print("[ERROR] No se puede ejecutar la simulación física sin el motor PyMEEP.")
        return

    print("[START] Configurando simulación electromagnética FDTD en MEEP...")
    
    # ── Parámetros de la simulación ─────────────────────────────────
    wvl = 1.55       # Longitud de onda en micrómetros (1550 nm)
    fcen = 1 / wvl   # Frecuencia central en unidades Meep
    df = 0.3 * fcen  # Ancho de banda de frecuencia
    
    # Dimensiones de la celda de simulación (micrómetros)
    sx = 30
    sy = 16
    cell = mp.Vector3(sx, sy, 0)
    
    # Índices de refracción
    n_si = 3.47     # Silicio (Núcleo de la guía de onda)
    n_sio2 = 1.44   # Dióxido de silicio (Revestimiento/Sustrato)
    
    # ── Geometría del MZI (Mach-Zehnder) ────────────────────────────
    # Ancho de la guía de onda estándar: 500 nm (0.5 um)
    w_guia = 0.5
    
    # Definición de materiales
    silicon = mp.Medium(index=n_si)
    
    # Lista de geometrías
    geometria = [
        # Sustrato de fondo completo (Dióxido de Silicio)
        mp.Block(mp.Vector3(mp.inf, mp.inf, mp.inf),
                 material=mp.Medium(index=n_sio2)),
        
        # Guía de onda de Entrada
        mp.Block(mp.Vector3(10, w_guia, mp.inf),
                 center=mp.Vector3(-10, 0, 0),
                 material=silicon),
                 
        # Brazo Superior del MZI
        mp.Block(mp.Vector3(12, w_guia, mp.inf),
                 center=mp.Vector3(1, 3.0, 0),
                 material=silicon),
                 
        # Brazo Inferior del MZI
        mp.Block(mp.Vector3(12, w_guia, mp.inf),
                 center=mp.Vector3(1, -3.0, 0),
                 material=silicon),
                 
        # Guía de onda de Salida
        mp.Block(mp.Vector3(10, w_guia, mp.inf),
                 center=mp.Vector3(10, 0, 0),
                 material=silicon)
    ]
    
    # ── Fuente de luz láser (Entrada Izquierda) ─────────────────────
    # Inyectamos una fuente de haz continuo (ContinuousSource) a 1550nm
    fuentes = [
        mp.Source(
            mp.ContinuousSource(frequency=fcen, width=20),
            component=mp.Ez,
            center=mp.Vector3(-14, 0, 0),
            size=mp.Vector3(0, 2, 0)
        )
    ]
    
    # Capas absorbentes (PML) en los bordes para evitar reflexiones espurias
    capas_pml = [mp.PML(1.0)]
    
    # Resolución de grilla (píxeles por micrómetro). 20px = resolución de 50nm.
    resolucion = 20 
    
    # ── Inicializar simulador ───────────────────────────────────────
    sim = mp.Simulation(
        cell_size=cell,
        boundary_layers=capas_pml,
        geometry=geometria,
        sources=fuentes,
        resolution=resolucion
    )
    
    # Correr la simulación hasta alcanzar un estado estacionario (steady-state)
    print("[RUN] Resolviendo ecuaciones de Maxwell en el tiempo...")
    sim.run(until=120)
    
    # Obtener el campo eléctrico Ez resultante
    ez_data = sim.get_array(center=mp.Vector3(), size=cell, component=mp.Ez)
    
    # Exportar datos de campo a un archivo CSV para graficar
    archivo_csv = "resultado_campo_mzi.csv"
    np.savetxt(archivo_csv, ez_data, delimiter=",")
    
    print(f"\n[COMPLETE] Simulación finalizada. Campo electromagnético Ez guardado en '{archivo_csv}'.")
    print("Puedes importar esta matriz en Python (matplotlib) para graficar los frentes de onda ópticos:")
    print("  import matplotlib.pyplot as plt")
    print("  data = np.loadtxt('resultado_campo_mzi.csv', delimiter=',')")
    print("  plt.imshow(data, cmap='RdBu', extent=[-15, 15, -8, 8])")
    print("  plt.show()")

if __name__ == "__main__":
    correr_simulacion()
