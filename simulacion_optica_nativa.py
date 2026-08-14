# -*- coding: utf-8 -*-
"""
OptiLUN: Simulador FDTD 2D de Ondas Electromagnéticas (Física Pura)
Simula un Interferómetro Mach-Zehnder (XOR) en Silicio sobre SiO2.
Compara la propagación con interferencia constructiva (A=0, B=0) 
frente a la destructiva (A=1, B=0) con desfase de pi.
Ejecución: python3 simulacion_optica_nativa.py
Genera la imagen "resultado_mzi_onda.png".
"""

import math
import numpy as np
import matplotlib.pyplot as plt

def simular_caso(fase_shift=False):
    # Dimensiones de la grilla (píxeles)
    Nx, Ny = 450, 180
    steps = 1100
    
    # Parámetros físicos normalizados (c=1, dx=1, dy=1)
    dt = 0.5
    wavelength = 28.0 # Wavelength in grid points
    fcen = 1.0 / wavelength
    
    # Índices de refracción
    n_clad = 1.44  # SiO2
    n_core = 3.47  # Silicio
    
    # Definir grilla de permitividad dieléctrica (epsilon = n^2)
    eps = np.ones((Nx, Ny)) * (n_clad ** 2)
    
    # ── DIBUJAR GEOMETRÍA DEL MZI ──────────────────────────────────
    w = 8 # Ancho de guía (400 nm a escala)
    
    # 1. Guía de entrada
    eps[0:100, 90-w//2:90+w//2] = n_core ** 2
    
    # 2. Splitter Y (Entrada)
    for x in range(100, 160):
        t = (x - 100) / 60.0
        # Curva suave cosenoidal (S-bend)
        y_sup = 90 + 35 * (1 - math.cos(math.pi * t)) / 2
        y_inf = 90 - 35 * (1 - math.cos(math.pi * t)) / 2
        eps[x, int(y_sup - w//2):int(y_sup + w//2)] = n_core ** 2
        eps[x, int(y_inf - w//2):int(y_inf + w//2)] = n_core ** 2
        
    # 3. Brazos paralelos (Región de Modulación)
    # Brazo Superior
    n_upper = n_core
    if fase_shift:
        # Modificar el índice ligeramente en el brazo superior para inducir desfase de pi
        # d_fase = 2 * pi * L * dn / lambda = pi -> dn = lambda / (2 * L)
        # L = 140 px, lambda = 28 -> dn = 28 / 280 = 0.1
        n_upper = n_core - 0.1
        
    eps[160:300, 125-w//2:125+w//2] = n_upper ** 2
    
    # Brazo Inferior (Permanece sin cambios)
    eps[160:300, 55-w//2:55+w//2] = n_core ** 2
    
    # 4. Combinador Y (Salida)
    for x in range(300, 360):
        t = (x - 300) / 60.0
        y_sup = 125 - 35 * (1 - math.cos(math.pi * t)) / 2
        y_inf = 55 + 35 * (1 - math.cos(math.pi * t)) / 2
        eps[x, int(y_sup - w//2):int(y_sup + w//2)] = n_core ** 2
        eps[x, int(y_inf - w//2):int(y_inf + w//2)] = n_core ** 2
        
    # 5. Guía de salida
    eps[360:Nx, 90-w//2:90+w//2] = n_core ** 2
    
    # ── MÁSCARA ABSORBENTE PML (BORDES) ─────────────────────────────
    # Para evitar que las ondas reboten en los bordes de la simulación
    damp = np.ones((Nx, Ny))
    border = 20
    for x in range(Nx):
        for y in range(Ny):
            d_x = min(x, Nx - 1 - x)
            d_y = min(y, Ny - 1 - y)
            d_min = min(d_x, d_y)
            if d_min < border:
                factor = (border - d_min) / border
                damp[x, y] = 1.0 - 0.09 * (factor ** 2)
                
    # ── CAMPOS ELECTROMAGNÉTICOS ────────────────────────────────────
    Ez = np.zeros((Nx, Ny))
    Hx = np.zeros((Nx, Ny))
    Hy = np.zeros((Nx, Ny))
    
    # ── BUCLE DE SIMULACIÓN FDTD ────────────────────────────────────
    for step in range(steps):
        # 1. Actualizar Campo Magnético H (Nodos intermedios)
        Hx[:, :-1] -= dt * (Ez[:, 1:] - Ez[:, :-1])
        Hy[:-1, :] += dt * (Ez[1:, :] - Ez[:-1, :])
        
        # Aplicar absorción en bordes para H
        Hx *= damp
        Hy *= damp
        
        # 2. Actualizar Campo Eléctrico Ez (Ecuación de Faraday)
        Ez[1:, 1:] += (dt / eps[1:, 1:]) * (
            (Hy[1:, 1:] - Hy[:-1, 1:]) - (Hx[1:, 1:] - Hx[1:, :-1])
        )
        
        # Inyectar haz continuo sinusoidal en la entrada (x=10)
        # Rampa suave al inicio para evitar transitorios agresivos
        rampa = min(1.0, step / 100.0)
        Ez[10, 90-w//2:90+w//2] = math.sin(2 * math.pi * fcen * step * dt) * rampa
        
        # Aplicar absorción en bordes para Ez
        Ez *= damp
        
    return Ez, eps

def main():
    print("[RUN] Iniciando simulación FDTD Caso A (Entradas en Fase: A=0, B=0)...")
    Ez_fase, eps_fase = simular_caso(fase_shift=False)
    
    print("[RUN] Iniciando simulación FDTD Caso B (Desfase de pi activo: A=1, B=0)...")
    Ez_desfase, eps_desfase = simular_caso(fase_shift=True)
    
    print("[PLOT] Graficando resultados ópticos...")
    fig, axes = plt.subplots(2, 1, figsize=(10, 7))
    
    # Caso A
    im0 = axes[0].imshow(Ez_fase.T, cmap="RdBu", vmin=-1.0, vmax=1.0, origin="lower")
    # Dibujar contorno de guías de onda
    axes[0].contour(eps_fase.T, levels=[4.0], colors="black", linewidths=0.5, alpha=0.4)
    axes[0].set_title("Caso A: Canales en Fase (A=0, B=0) -> INTERFERENCIA CONSTRUCTIVA (OUT=1)", fontsize=10, color="#00ffcc", fontweight="bold")
    axes[0].set_ylabel("Ancho (y)", fontsize=8)
    axes[0].tick_params(labelsize=7)
    
    # Caso B
    im1 = axes[1].imshow(Ez_desfase.T, cmap="RdBu", vmin=-1.0, vmax=1.0, origin="lower")
    axes[1].contour(eps_desfase.T, levels=[4.0], colors="black", linewidths=0.5, alpha=0.4)
    axes[1].set_title("Caso B: Desfase de pi en Brazo Sup (A=1, B=0) -> INTERFERENCIA DESTRUCTIVA (OUT=0)", fontsize=10, color="#ff4466", fontweight="bold")
    axes[1].set_xlabel("Propagación (x)", fontsize=8)
    axes[1].set_ylabel("Ancho (y)", fontsize=8)
    axes[1].tick_params(labelsize=7)
    
    # Ajustar estilos de fondo a oscuro
    for ax in axes:
        ax.set_facecolor("#020813")
        ax.spines['bottom'].set_color('#1e293b')
        ax.spines['top'].set_color('#1e293b')
        ax.spines['left'].set_color('#1e293b')
        ax.spines['right'].set_color('#1e293b')
        ax.xaxis.label.set_color('#94a3b8')
        ax.yaxis.label.set_color('#94a3b8')
        ax.title.set_color('#e2e8f0')
        ax.tick_params(colors='#64748b')
        
    fig.patch.set_facecolor('#020813')
    plt.tight_layout()
    
    archivo_salida = "resultado_mzi_onda.png"
    plt.savefig(archivo_salida, dpi=180, facecolor=fig.get_facecolor(), edgecolor='none')
    print(f"\n[COMPLETE] Imagen de simulación física grabada en: {archivo_salida}")

if __name__ == "__main__":
    main()
