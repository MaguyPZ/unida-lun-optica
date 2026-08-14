# OptiLUN: Unidad Aritmética Lógica Todo-Óptica (All-Optical ALU)
## Iniciativa de Hardware Libre para Cómputo Fotónico a la Velocidad de la Luz

Este repositorio contiene la arquitectura de diseño, simuladores interactivos web, scripts de diseño de máscaras litográficas y resolvedores de ecuaciones electromagnéticas FDTD para **OptiLUN**: un co-procesador y enrutador todo-óptico diseñado para operar de forma nativa sobre flujos de luz utilizando multiplexación WDM de 64 canales.

---

## Visuales del Prototipo y la Tecnología

### 1. El Concepto de Hardware OPU-1U (Chasis de Rack 1U)
Diseño conceptual del procesador todo-óptico en formato rack 1U. El panel frontal integra los acoplamientos de fibra óptica WDM de 64 canales, mientras que el módulo superior transparente muestra el circuito integrado fotónico (PIC) de silicio iluminado por los láseres portadores.

![Prototipo de Hardware OPU-1U](opu_chassis_render.jpg)

### 2. Esquema Lógico de Ruteo de Hardware (Planos SPGA)
Diagrama de bloques de ingeniería que ilustra la arquitectura de ruteo del Arreglo de Compuertas Fotónicas de Silicio (Silicon Photonics Gate Array - SPGA). Muestra el flujo de señales desde la entrada de 64 canales, el demultiplexado WDM, el procesamiento paralelo a través de buffers, compuertas cristalinas (AND, OR, NOT, XOR), moduladores de fase y amplificadores ópticos de semiconductor (SOA), hasta la multiplexación final hacia la fibra de salida.

![Esquema Lógico del Hardware OptiLUN](hardware_schematic.jpg)

### 3. Layout Litográfico de las Guías de Onda (CAD GDSII)
Plano geométrico del circuito integrado fotónico generado programáticamente. A la izquierda se observa el Interferómetro Mach-Zehnder (MZI) utilizado para la lógica XOR, y a la derecha el acoplador direccional de gap nanométrico utilizado para la compuerta AND.

![Máscara GDSII de Guías de Onda de Silicio](silicon_photonics_layout.jpg)

### 3. Simulación de Frentes de Onda (FDTD Electromagnético)
Simulación física que resuelve las ecuaciones de Maxwell. Muestra el comportamiento óptico de la luz a 1550nm interfiriendo constructivamente (salida activa 1) y destructivamente (salida nula 0) dependiendo del desfase acumulado en los brazos.

![Simulación de Onda FDTD MZI](resultado_mzi_onda.png)

---

## 1. Mapa y Estructura del Repositorio

El proyecto está compuesto por los siguientes archivos organizados por función:

### 🖥️ Simuladores Interactivos (HTML5/Canvas)
*   **[`index.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/index.html)**: Simulador base (Compuerta Simple). Permite probar compuertas ópticas individuales (AND, OR, NOT, XOR).
*   **[`semisumador.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/semisumador.html)**: Simulador interactivo de Semisumador (Half Adder) fotónico.
*   **[`sumador_completo.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/sumador_completo.html)**: Simulador de Sumador Completo (Full Adder) óptico encadenado.
*   **[`alu_4bit.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/alu_4bit.html)**: Simulador interactivo de la Unidad Aritmética Lógica (ALU) fotónica de 4 bits.
*   **[`realidad_fisica.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/realidad_fisica.html)**: Simulador avanzado de Realidad Física modelando pérdidas reales de inserción, ruido de fase térmico y rectificación Peltier.
*   **[`opu1u-wdm.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/opu1u-wdm.html)** / **[`simulador-opu1u.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/simulador-opu1u.html)**: Simulador del chasis 1U de rack con 64 canales WDM en paralelo y Realidad Física de Canvas.
*   **[`articulo.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/articulo.html)**: Artículo científico en formato web premium e interactivo. Contiene simulaciones en vivo de partículas/haces electromagnéticos y calculadoras dinámicas de presupuestos de latencia y potencia.

### 📐 Diseño de Chip y Litografía (GDSII)
*   **[`diseno_fotonico_klayout.py`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/diseno_fotonico_klayout.py)**: Script en Python para la API de KLayout. Genera el archivo físico de máscara litográfica.
*   **[`OptiLUN_Layout.gds`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_Layout.gds)**: Archivo final de diseño en formato binario estándar GDSII. Contiene las celdas físicas del MZI (XOR), Combinador Y (OR) y Acoplador Direccional con gap de 300nm (AND) listo para fundición (foundry).

### ⚡ Simulación Electromagnética FDTD (Resolución de Ecuaciones de Maxwell)
*   **[`simulacion_optica_nativa.py`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/simulacion_optica_nativa.py)**: Simulador FDTD 2D en Python puro. Resuelve las ecuaciones de Maxwell para ondas de luz de $1550\text{ nm}$ propagándose a través del MZI.
*   **[`resultado_mzi_onda.png`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/resultado_mzi_onda.png)**: Gráfico de salida de la simulación electromagnética de ondas FDTD.
*   **[`simulacion_meep.py`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/simulacion_meep.py)**: Plantilla de simulación avanzada basada en la biblioteca científica PyMEEP (MIT).

### 📚 Documentación de Diseño Científico e Industrial
*   **[`OptiLUN_Documento_Tecnico.md`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_Documento_Tecnico.md)**: Fundamentos cuánticos y físicos detallados de cada compuerta.
*   **[`OptiLUN_OPU1U_Plan.md`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_OPU1U_Plan.md)**: Especificación del hardware OPU-1U a nivel de rack de servidores.
*   **[`OptiLUN_Revision_Critica.md`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_Revision_Critica.md)**: Análisis de viabilidad y justificaciones de pérdidas de fan-out y cascadabilidad.
*   **[`OptiLUN_Analisis_Industria.md`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_Analisis_Industria.md)**: Mapeo competitivo frente a arquitecturas híbridas comerciales (Lightmatter, Akhetonics).
*   **[`OptiLUN_Estrategia_Mercado.md`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_Estrategia_Mercado.md)**: Estrategia de lanzamiento, nichos de mercado (telecom, LiDAR, cripto) y plan de patentes.
*   **[`OptiLUN_Alcance_Pros_Contras.md`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_Alcance_Pros_Contras.md)**: Matriz técnica de alcance y análisis detallado de pros/contras de la tecnología.
*   **[`OptiLUN_Ruta_Ejecucion.md`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_Ruta_Ejecucion.md)**: Ruta de ejecución estratégica del proyecto (Fases 1, 2 y 3).

---

## 2. Guía de Inicio Rápido

### A. Probar los Simuladores e Interfaces (Sin dependencias)
Simplemente haz doble clic o abre con tu navegador web los siguientes archivos:
1.  **[`index.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/index.html)** para probar la lógica de sumadores bit a bit y atenuación de compuertas lógicas.
2.  **[`opu1u-wdm.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/opu1u-wdm.html)** para activar la vista "Realidad Física" y operar los 64 hilos WDM en paralelo.
3.  **[`articulo.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/articulo.html)** para leer el paper científico formal e interactuar con los frentes de onda y la calculadora de presupuestos ópticos.

### B. Generar o Modificar el Archivo de Litografía GDSII
Para recompilar la máscara física GDSII de los cristales lógicos fotónicos:
1.  Asegúrate de tener instalada la librería `klayout`:
    ```bash
    pip3 install klayout --break-system-packages
    ```
2.  Ejecuta el script generador:
    ```bash
    python3 diseno_fotonico_klayout.py
    ```
3.  Abre el archivo resultante **[`OptiLUN_Layout.gds`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/OptiLUN_Layout.gds)** en la interfaz gráfica del software CAD KLayout.

### C. Ejecutar la Simulación Electrónica de Propagación de Ondas FDTD 2D
Para simular cómo se comportan físicamente los frentes de onda de luz cruzando el MZI (interferencia destructiva/constructiva) resolviendo las ecuaciones de Maxwell:
1.  Ejecuta el resolvedor FDTD en Python puro:
    ```bash
    python3 simulacion_optica_nativa.py
    ```
2.  Abre la imagen resultante **[`resultado_mzi_onda.png`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/resultado_mzi_onda.png)** para ver los gráficos RdBu (rojo/azul) de la oscilación del campo eléctrico $E_z$.

---

## 3. Filosofía e Iniciativa Abierta

OptiLUN es una propuesta de **Hardware Libre** licenciada bajo los términos de la **CERN Open Hardware Licence v2 - Strongly Reciprocal (CERN-OHL-S)**. 

Creemos que para acelerar el fin del cuello de botella térmico y de procesamiento que detiene a la IA y las telecomunicaciones globales, las bases de la computación fotónica directa deben estar abiertas a la colaboración mundial de científicos, universidades e industrias ópticas integradas (PIC).
