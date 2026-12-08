# UIII Act 6: Preparación y Evaluación de Imágenes para Visión Artificial (`u3-p4-prep-img-1440`)
- **Alumno:** Marco Morquecho
- **Número de Control (NC):** 1440
- **Número de Lista:** 43 (Pareja de palabras: **Trompeta** y **Trombón**)
- **Código Principal:** [`codigopy-1440/p4-preparacion-img-1440.py`](./codigopy-1440/p4-preparacion-img-1440.py)
- **Reporte CSV:** [`resultados-img-1440/reporte_preparacion.csv`](./resultados-img-1440/reporte_preparacion.csv)

---

## 1. Estructura de Carpetas y Archivos

    u3-p4-prep-img-1440/
    ├── img-original-1440/
    │   ├── trompeta/                        # 5 imágenes originales de trompetas
    │   └── trombon/                         # 5 imágenes originales de trombones
    ├── img-preparadas-1440/
    │   ├── trompeta/                        # Imágenes 224x224 (.jpg) + tensores (.npy)
    │   └── trombon/                         # Imágenes 224x224 (.jpg) + tensores (.npy)
    ├── codigopy-1440/
    │   └── p4-preparacion-img-1440.py       # Código principal en Python
    ├── resultados-img-1440/
    │   ├── reporte_preparacion.csv          # Reporte automático de evaluación
    │   └── comparativa_preparacion-1440.png # Evidencia visual consolidada
    ├── leeme.md                             # Documentación numerada con resultados e imágenes
    └── requirements.txt                     # Dependencias congeladas del proyecto

---

## 2. Desarrollo Numerado Paso a Paso

1. **Identificación de tamaño y formato de las imágenes:** Se inspeccionaron las 10 imágenes originales (`5` de `trompeta` y `5` de `trombon`), detectando sus dimensiones iniciales (`ancho × alto`) y canales BGR mediante `cv2.imread()`.
2. **Organización de imágenes en carpetas por categoría:** Se estructuraron los directorios `img-original-1440/trompeta` y `img-original-1440/trombon`, replicando exactamente la misma clasificación en `img-preparadas-1440/`.
3. **Cambio de tamaño a dimensiones uniformes (`224 × 224` píxeles):** Se redimensionaron todas las fotografías a `224 × 224` píxeles utilizando `cv2.resize(..., interpolation=cv2.INTER_AREA)` para estandarizar la entrada del modelo.
4. **Conversión a formato común (`.jpg` y `.npy`):** Cada imagen procesada se guardó en formato visual estándar `.jpg` y en arreglo numérico `.npy` listo para entrenamiento.
5. **Normalización de los valores de píxeles (`0.0` a `1.0`):** Se transformaron los valores enteros `[0, 255]` a flotantes `float32` divididos entre `255.0`, garantizando valores acotados en el rango `[0.000, 1.000]`.
6. **Evaluación automática de calidad:** Se verificó mediante código que cada archivo cumpliera exactamente con dimensiones `224 × 224`, normalización válida y existencia en disco, generando `reporte_preparacion.csv` con el **100% de imágenes aprobadas (`10/10`)**.

---

## 3. Tabla de Resultados Evaluados (`reporte_preparacion.csv`)

| Categoría | Archivo Original | Tamaño Original | Tamaño Preparado | Rango Normalizado | Evaluación |
| :--- | :--- | :---: | :---: | :---: | :---: |
| trompeta | `trompeta1.jpg` | 640×480 | 224×224 | 0.047 – 0.996 | **APROBADA** |
| trompeta | `trompeta2.jpg` | 800×600 | 224×224 | 0.055 – 0.973 | **APROBADA** |
| trompeta | `trompeta3.jpg` | 512×384 | 224×224 | 0.043 – 0.973 | **APROBADA** |
| trompeta | `trompeta4.jpg` | 720×540 | 224×224 | 0.055 – 0.973 | **APROBADA** |
| trompeta | `trompeta5.jpg` | 600×450 | 224×224 | 0.059 – 0.98 | **APROBADA** |
| trombon | `trombon1.jpg` | 640×480 | 224×224 | 0.043 – 0.992 | **APROBADA** |
| trombon | `trombon2.jpg` | 800×600 | 224×224 | 0.051 – 0.976 | **APROBADA** |
| trombon | `trombon3.jpg` | 512×384 | 224×224 | 0.051 – 0.973 | **APROBADA** |
| trombon | `trombon4.jpg` | 720×540 | 224×224 | 0.059 – 0.957 | **APROBADA** |
| trombon | `trombon5.jpg` | 600×450 | 224×224 | 0.051 – 0.984 | **APROBADA** |

---

## 4. Salida Ejecutada en Consola

```text
===================================================================
UIII Act 6: Preparacion y Evaluacion de Imagenes (Trompeta y Trombon)
Alumno: Marco Morquecho | NC: 1440 | Lista: 43
===================================================================

Iniciando preparacion de imagenes...

Procesando [trompeta]: trompeta1.jpg
   Dimensiones originales: 640 x 480 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.047 a 0.996
   Evaluacion: APROBADA

Procesando [trompeta]: trompeta2.jpg
   Dimensiones originales: 800 x 600 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.055 a 0.973
   Evaluacion: APROBADA

Procesando [trompeta]: trompeta3.jpg
   Dimensiones originales: 512 x 384 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.043 a 0.973
   Evaluacion: APROBADA

Procesando [trompeta]: trompeta4.jpg
   Dimensiones originales: 720 x 540 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.055 a 0.973
   Evaluacion: APROBADA

Procesando [trompeta]: trompeta5.jpg
   Dimensiones originales: 600 x 450 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.059 a 0.980
   Evaluacion: APROBADA

Procesando [trombon]: trombon1.jpg
   Dimensiones originales: 640 x 480 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.043 a 0.992
   Evaluacion: APROBADA

Procesando [trombon]: trombon2.jpg
   Dimensiones originales: 800 x 600 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.051 a 0.976
   Evaluacion: APROBADA

Procesando [trombon]: trombon3.jpg
   Dimensiones originales: 512 x 384 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.051 a 0.973
   Evaluacion: APROBADA

Procesando [trombon]: trombon4.jpg
   Dimensiones originales: 720 x 540 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.059 a 0.957
   Evaluacion: APROBADA

Procesando [trombon]: trombon5.jpg
   Dimensiones originales: 600 x 450 (3 canales)
   Dimensiones nuevas: 224 x 224
   Rango normalizado: 0.051 a 0.984
   Evaluacion: APROBADA

==================================================
RESUMEN DE LA PRACTICA - MARCO MORQUECHO (NC: 1440)
==================================================
Imagenes procesadas: 10
Imagenes aprobadas:  10
Imagenes a revisar:  0
Reporte guardado en: C:\Users\Alumno\Downloads\uii-act6-1440\u3-p4-prep-img-1440\resultados-img-1440\reporte_preparacion.csv
PRACTICA TERMINADA EXITOSAMENTE
```

---

## 5. Evidencias Visuales de las Imágenes Preparadas (Marco Morquecho — NC: 1440)

![Comparativa de Preparacion - Marco Morquecho NC 1440](./resultados-img-1440/comparativa_preparacion-1440.png)

### Muestras Individuales Guardadas en `img-preparadas-1440/`

| Categoría Trompeta (`224×224`) | Categoría Trombón (`224×224`) |
| :---: | :---: |
| ![Trompeta 1](./img-preparadas-1440/trompeta/trompeta1.jpg) | ![Trombon 1](./img-preparadas-1440/trombon/trombon1.jpg) |
| ![Trompeta 2](./img-preparadas-1440/trompeta/trompeta2.jpg) | ![Trombon 2](./img-preparadas-1440/trombon/trombon2.jpg) |

---

**Elaborado por:** Marco Morquecho | **NC:** 1440 | **Lista:** 43 (Trompeta y Trombón)
