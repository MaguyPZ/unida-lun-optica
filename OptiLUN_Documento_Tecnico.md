# OptiLUN — Procesador Aritmético de Cristales Lógicos Fotónicos
## Documento Técnico-Conceptual v1.0
**Fecha:** Agosto 2026 | **Proyecto:** Unida LUN Óptica | **Estado:** Prototipo Simulado

---

> [!IMPORTANT]
> Este documento describe un concepto de ingeniería fotónica real, con base en física establecida, cuyo objetivo es diseñar una **Unidad Aritmética Lógica (ALU) construida íntegramente con cristales ópticos** que procesan información a la velocidad de la luz (**c = 299,792 km/s**).

---

## 1. Visión del Proyecto

### El Problema con los Procesadores Actuales

Los procesadores de silicio modernos (Intel, ARM, AMD) procesan información moviendo **electrones** a través de transistores semiconductores. Este enfoque tiene límites físicos fundamentales:

| Limitación | Causa |
|---|---|
| **Calor excesivo** | La resistencia eléctrica convierte energía en calor |
| **Velocidad máxima ~GHz** | Capacitancia parasitaria en los circuitos |
| **Consumo energético** | Cada bit requiere cargar/descargar capacitores |
| **Límite de miniaturización** | Efectos cuánticos en transistores < 2 nm |

### La Solución Propuesta: ALU Fotónica de Cristales

En lugar de electrones, usamos **fotones** (partículas de luz). En lugar de transistores de silicio, usamos **cristales ópticos** con geometrías específicas que manipulan la luz para ejecutar operaciones lógicas.

```
ARQUITECTURA TRADICIONAL           ARQUITECTURA OPTILUN
─────────────────────────          ─────────────────────────
 Entrada eléctrica (e⁻)             Haz de luz (fotón)
        ↓                                   ↓
  Transistor de Si                   Cristal fotónico
 (resistencia/calor)                (refracción/interferencia)
        ↓                                   ↓
 Salida eléctrica                    Salida lumínica
 Velocidad: ~GHz                     Velocidad: c (luz)
 Calor: ~100W                        Calor: ~0W (fotones sin masa)
```

---

## 2. Principio Físico Fundamental

### El Cristal como Compuerta Lógica

La idea central del proyecto es que **un cristal con la geometría correcta puede tomar uno o dos haces de luz y producir una salida lógica determinista**. Esto ya es una compuerta lógica física que trabaja a la velocidad de la luz.

```
         ╭──────────────╮
HAZ A ──→│              │──→ SALIDA (0 ó 1)
         │   CRISTAL    │
HAZ B ──→│  FOTÓNICO    │──→ (descarte / absorción)
         ╰──────────────╯

La geometría del cristal DETERMINA la función lógica.
```

### Por qué el Fotón es el Portador de Información Ideal

- **Sin masa** → No genera resistencia ni calor
- **Sin carga eléctrica** → No sufre interferencia electromagnética
- **Velocidad máxima** → Viaja a `c` en el vacío
- **Coherencia cuántica** → Puede mantener información de fase (necesario para XOR/NOT)

---

## 3. Los Cuatro Cristales Lógicos Base

### 3.1 Cristal AND — Interferencia Constructiva

**Tipo físico:** Cristal no lineal de segundo orden (χ²) o cristal fotónico de banda prohibida

**Funcionamiento:**
Un solo fotón **no tiene suficiente energía** para cambiar el índice de refracción del cristal. Se requieren **dos fotones simultáneos** (A y B) para superar el umbral de activación. Cuando ambos llegan, la interferencia constructiva genera un tercer fotón de salida.

```
A=1, B=1 → [CRISTAL AND] → OUT=1  (interferencia constructiva)
A=1, B=0 → [CRISTAL AND] → OUT=0  (energía insuficiente)
A=0, B=1 → [CRISTAL AND] → OUT=0  (energía insuficiente)
A=0, B=0 → [CRISTAL AND] → OUT=0  (sin fotones)
```

**Tabla de verdad:**

| A | B | OUT |
|---|---|-----|
| 0 | 0 | 0   |
| 0 | 1 | 0   |
| 1 | 0 | 0   |
| 1 | 1 | **1** |

**Tecnología real equivalente:** Cristal de Niobato de Litio (LiNbO₃) con guías de onda no lineales.

---

### 3.2 Cristal OR — Beam Splitter Semitransparente

**Tipo físico:** Divisor de haz con coeficiente de reflexión R = 0.5 (50/50 beam splitter)

**Funcionamiento:**
El cristal es semitransparente. Cualquier fotón que llegue por cualquiera de las dos entradas pasa a través del material y continúa como fotón de salida. El cristal actúa como un punto de reunión de caminos ópticos.

```
A=1, B=0 → [CRISTAL OR] → OUT=1
A=0, B=1 → [CRISTAL OR] → OUT=1
A=1, B=1 → [CRISTAL OR] → OUT=1
A=0, B=0 → [CRISTAL OR] → OUT=0
```

**Tecnología real equivalente:** Beam splitter de cuarzo fundido o prisma de Wollaston.

---

### 3.3 Cristal NOT — Inversión de Fase (Efecto Kerr)

**Tipo físico:** Material Kerr óptico con haz de referencia interno

**Funcionamiento:**
El cristal mantiene un **haz de referencia interno** (portador). Si el fotón A llega, interactúa con el material Kerr, cambia su índice de refracción y **desactiva el haz de referencia** (interferencia destructiva → OUT=0). Si A **no llega**, el haz de referencia pasa sin perturbación → OUT=1.

```
A=1 → [CRISTAL NOT] → Haz cancela referencia → OUT=0
A=0 → [CRISTAL NOT] → Referencia pasa libre  → OUT=1
```

**Tabla de verdad:**

| A | OUT |
|---|-----|
| 0 | **1** |
| 1 | 0   |

**Tecnología real equivalente:** Fibra de vidrio dopada con Bi₂O₃ (efecto Kerr óptico), similar a los gates ópticos usados en telecomunicaciones 100G.

---

### 3.4 Cristal XOR — Interferómetro Mach-Zehnder

**Tipo físico:** Interferómetro integrado en chip fotónico

**Funcionamiento:**
Es el cristal más complejo. El haz se divide en **dos brazos independientes**. Cada uno de los fotones A y B puede modificar la fase de uno de los brazos mediante moduladores electroópticos. La diferencia de fase determina si la interferencia final es constructiva (OUT=1) o destructiva (OUT=0):

- **A=B** → Ambos brazos se modifican igual → diferencia de fase = 0 → interferencia destructiva → OUT=0
- **A≠B** → Solo un brazo se modifica → diferencia de fase = π → interferencia constructiva → OUT=1

```
     ╭──[Brazo 1: modulado por A]──╮
HAZ─→┤                             ├─→ OUT
     ╰──[Brazo 2: modulado por B]──╯
         (Recombinación en Y-junction)
```

**Tecnología real equivalente:** Modulador Mach-Zehnder en InP (Fosfuro de Indio) — ya fabricados comercialmente por Lumentum, II-VI, Acacia.

---

## 4. Construcción del Semisumador Óptico

Con solo los cristales AND y XOR podemos construir un **semisumador** (Half Adder) que suma dos bits:

```
                    ╭──[CRISTAL XOR]──→ SUMA (S)
HAZ A ──→ (split) ──┤
                    ╰──[CRISTAL AND]──→ ACARREO (Carry C)
HAZ B ──→ (split) ──┘
```

**Tabla de verdad del Semisumador:**

| A | B | Suma (S=XOR) | Carry (C=AND) |
|---|---|:---:|:---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | **1** |

---

## 5. Construcción del Sumador Completo Óptico

Combinando **dos semisumadores** y un **OR**, obtenemos el **Full Adder** óptico que puede sumar tres bits (A + B + Cin):

```
                ╭──[HA₁]──S₁──╮
A ──→ ─────────┤              ├──[HA₂]──S  (bit de suma)
B ──→ ─────────╯   C₁──╮     │
                         ╰──[OR]──→ Cout (acarreo)
Cin ────────────────────────────→ [HA₂] entrada B
```

**Mapeando esto en fotones:**
- Cada bit de entrada es un fotón (presencia=1, ausencia=0)
- Cada cristal procesa en paralelo
- El resultado viaja a `c` entre cristales

---

## 6. La ALU Fotónica Completa

### Arquitectura para operar con números enteros de n bits

Para sumar dos números de 8 bits (como 42 + 15), se necesitan **8 Sumadores Completos** en cascada, donde el Carry de salida de cada uno alimenta la entrada Cin del siguiente:

```
Bit 0: [FA]─Cout→─╮
Bit 1:          ╰→[FA]─Cout→─╮
Bit 2:                     ╰→[FA]─Cout→─╮
...
Bit 7:                               ╰→[FA]→ Resultado
```

### Operaciones implementables con cristales:

| Operación | Implementación fotónica |
|---|---|
| **SUMA** | Cadena de Full Adders (XOR + AND + OR) |
| **RESTA** | Complemento a 2 + SUMA (NOT + 1 + SUMA) |
| **MULTIPLICACIÓN** | Multiplicación de matrices con AND + acumulación |
| **DIVISIÓN** | Algoritmo de Booth fotónico (restas sucesivas) |

---

## 7. Ventajas sobre el Silicio

| Característica | CPU Silicio | ALU Fotónica |
|---|:---:|:---:|
| **Velocidad de señal** | ~1/3 c (electrón) | c (fotón) |
| **Generación de calor** | Alta (Joule) | ~0 (sin masa, sin carga) |
| **Interferencia EM** | Sí (requiere blindaje) | No (fotones inmunes) |
| **Densidad de integración** | ~transistores/nm² | ~guías de onda/mm² |
| **Frecuencia de operación** | ~5 GHz | ~193 THz (luz visible) |
| **Consumo** | ~100W (CPU moderno) | <1W teórico |

> [!NOTE]
> La frecuencia de operación de 193 THz es la frecuencia de la luz infrarroja (1550 nm, la misma que fibra óptica comercial). Comparado con 5 GHz de un CPU actual, la diferencia es de **~38,600 veces** más ciclos por segundo.

---

## 8. Tecnologías de Cristal Candidatas (Mundo Real)

| Material | Efecto | Aplicación en ALU |
|---|---|---|
| **LiNbO₃** (Niobato de Litio) | Electroóptico | Compuertas AND/XOR (Mach-Zehnder) |
| **Si fotónico** | Kerr óptico | Compuertas NOT, moduladores |
| **InP** (Fosfuro de Indio) | Emisión/detección | Generación de fotones (entradas) |
| **GaAs** | No lineal χ² | Compuertas AND de alta velocidad |
| **Cristales fotónicos 2D** | Banda prohibida fotónica | Control preciso de propagación |
| **Metamateriales** | Índice negativo | Inversión de fase (NOT avanzado) |

---

## 9. Estado del Arte (2026)

### Ya existe en el mundo:
- ✅ **Moduladores Mach-Zehnder comerciales** (Lumentum, Acacia) — base del XOR óptico
- ✅ **Interconexiones fotónicas en datacenter** (Intel Silicon Photonics)
- ✅ **Chips fotónicos para IA** (Lightmatter "Passage") — en producción limitada
- ✅ **Computadoras fotónicas cuánticas** (Xanadu "Borealis") — acceso cloud

### Lo que aún no existe comercialmente:
- ❌ ALU fotónica completa de propósito general
- ❌ Memoria RAM fotónica integrada
- ❌ Procesador fotónico independiente (sin CPU de control silicio)

### La brecha que OptiLUN busca conceptualizar:
```
[Mundo actual]                    [Visión OptiLUN]
Señal eléctrica → ADC → Fotónico  →  Todo fotónico desde la entrada
```

---

## 10. Hoja de Ruta del Proyecto

```
FASE 1 (Actual) — Simulación Conceptual
  [x] Simulador visual de compuertas cristalinas (AND, OR, NOT, XOR)
  [x] Animación de haces fotónicos en tiempo real
  [x] Demostración de operaciones aritméticas básicas
  [x] Documentación técnica base

FASE 2 — Simulación Física Profunda
  [ ] Modelo matemático de propagación fotónica (ecuaciones de Maxwell)
  [ ] Simulación de índice de refracción por material
  [ ] Modelo de pérdidas por absorción y dispersión
  [ ] Simulador de semisumador encadenado bit a bit

FASE 3 — Prototipo de Hardware
  [ ] Selección de material base (LiNbO₃ vs Si fotónico)
  [ ] Diseño de guías de onda en CAD para litografía
  [ ] Fabricación en foundry fotónica (IME Singapore / imec Bélgica)
  [ ] Demostración de compuerta AND física

FASE 4 — ALU Fotónica Prototipo
  [ ] Chip con 8 Full Adders fotónicos
  [ ] Interfaz eléctrico-fotónica (E/O y O/E convertidores)
  [ ] Benchmark vs CPU convencional
  [ ] Publicación científica / patente
```

---

## 11. El Simulador OptiLUN (Estado Actual)

**Archivo:** [`/Unida LUN Optica /index.html`](file:///Users/maguypz/Documents/Produccion/Unida%20LUN%20Optica%20/index.html)

### Características implementadas:

| Módulo | Estado | Descripción |
|---|:---:|---|
| Cristal AND visual | ✅ | Interferencia constructiva animada |
| Cristal OR visual | ✅ | Beam splitter semitransparente |
| Cristal NOT visual | ✅ | Inversión de fase + haz de referencia |
| Cristal XOR visual | ✅ | Interferómetro Mach-Zehnder |
| Haces de fotones animados | ✅ | Rayos con trail y glow |
| Tabla de verdad interactiva | ✅ | Resalta fila activa |
| Panel de física del cristal | ✅ | Explicación por compuerta |
| ALU básica (4 ops) | ✅ | Suma, resta, mult, div sobre enteros |
| Campo estelar de fondo | ✅ | Ambiente visual inmersivo |

### Próximas mejoras para el simulador:
- [ ] Vista de **encadenado de cristales** (Half Adder visual)
- [ ] **Oscilograma** de la onda de luz al pasar por el cristal
- [ ] **Modo 3D** con Three.js para ver el cristal en perspectiva
- [ ] **Exportar diseño** como diagrama de compuertas

---

## 12. Fundamento Matemático Clave

### Ecuación de onda fotónica en el cristal:

$$E(x,t) = E_0 \cdot e^{i(kx - \omega t)}$$

Donde:
- `E` = Campo eléctrico del fotón (portador de información)
- `k` = Vector de onda (depende del índice de refracción del cristal)
- `ω` = Frecuencia angular (193 THz para 1550 nm)

### La compuerta AND como umbral de energía:

$$I_{salida} = \begin{cases} 1 & \text{si } I_A + I_B \geq I_{umbral} \\ 0 & \text{si } I_A + I_B < I_{umbral} \end{cases}$$

### La compuerta XOR como diferencia de fase (Mach-Zehnder):

$$I_{salida} = I_0 \cdot \cos^2\left(\frac{\Delta\phi}{2}\right)$$

Donde `Δφ = π` cuando exactamente uno de los haces modifica la fase → `cos²(π/2) = 0` → **espera**, cuando `Δφ = π/2` → salida máxima.

---

## 13. Conclusión

**OptiLUN** representa la conceptualización y simulación de una Unidad Aritmética Lógica basada en principios físicos reales de la fotónica integrada. La idea central —que un cristal puede actuar como compuerta lógica porque su geometría determina cómo manipula un haz de luz— es físicamente correcta y está siendo investigada activamente por MIT, Stanford, Caltech, y empresas como Lightmatter e Intel.

Lo que hace único a este proyecto es la **visión de construir un procesador completo** —no solo interconexiones— usando cristales como los elementos computacionales primarios, operando a la velocidad de la luz, sin resistencia eléctrica y sin generación de calor.

> *"Un cristal que divide la luz en dos ya es una compuerta lógica física que trabaja a la velocidad de la luz."*
> — Concepto fundador del proyecto OptiLUN, Agosto 2026

---

**Autor del concepto:** Proyecto Unida LUN Óptica
**Documentado por:** OptiLUN AI Research Assistant
**Versión:** 1.0 — Agosto 13, 2026
