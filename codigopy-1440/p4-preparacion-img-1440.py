# ===========================================================================
# UIII Act 6: Preparacion y Evaluacion de Imagenes para Vision Artificial
# Alumno: Marco Morquecho | NC: 1440 | Lista: 43 (Trompeta y Trombon)
# ===========================================================================
import cv2
import numpy as np
import os
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Detectar ruta base del proyecto automaticamente
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(SCRIPT_DIR).lower() == 'codigopy-1440':
    BASE_DIR = os.path.dirname(SCRIPT_DIR)
else:
    BASE_DIR = SCRIPT_DIR

# 1. Configuracion inicial
carpeta_original = os.path.join(BASE_DIR, 'img-original-1440')
carpeta_preparadas = os.path.join(BASE_DIR, 'img-preparadas-1440')
carpeta_resultados = os.path.join(BASE_DIR, 'resultados-img-1440')

ANCHO_DESTINO = 224
ALTO_DESTINO = 224

os.makedirs(carpeta_preparadas, exist_ok=True)
os.makedirs(carpeta_resultados, exist_ok=True)

categorias = ['trompeta', 'trombon']
reporte = []
imagenes_procesadas = 0
imagenes_aprobadas = 0
muestras_visuales = []

print('===================================================================')
print('UIII Act 6: Preparacion y Evaluacion de Imagenes (Trompeta y Trombon)')
print('Alumno: Marco Morquecho | NC: 1440 | Lista: 43')
print('===================================================================\n')
print('Iniciando preparacion de imagenes...\n')

# 2. Recorrer cada categoria y sus archivos
for categoria in categorias:
    ruta_origen = os.path.join(carpeta_original, categoria)
    ruta_destino = os.path.join(carpeta_preparadas, categoria)
    os.makedirs(ruta_destino, exist_ok=True)

    if not os.path.exists(ruta_origen):
        print(f'La carpeta {ruta_origen} no existe. Saltando...')
        continue

    for nombre_archivo in sorted(os.listdir(ruta_origen)):
        if not nombre_archivo.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
            continue

        ruta_imagen = os.path.join(ruta_origen, nombre_archivo)
        nombre_sin_ext = os.path.splitext(nombre_archivo)[0]

        print(f'Procesando [{categoria}]: {nombre_archivo}')

        # 3. Leer la imagen
        imagen = cv2.imread(ruta_imagen)
        if imagen is None:
            print('   Error: No se pudo leer la imagen.')
            reporte.append([categoria, nombre_archivo, 'ERROR', '-', '-', '-', '-', '-', '-', 'REVISAR'])
            continue

        imagenes_procesadas += 1
        alto_orig, ancho_orig, canales = imagen.shape
        print(f'   Dimensiones originales: {ancho_orig} x {alto_orig} ({canales} canales)')

        # 4. Redimensionar la imagen a dimensiones uniformes (224 x 224)
        imagen_redimensionada = cv2.resize(imagen, (ANCHO_DESTINO, ALTO_DESTINO), interpolation=cv2.INTER_AREA)
        print(f'   Dimensiones nuevas: {ANCHO_DESTINO} x {ALTO_DESTINO}')

        # Guardar la imagen redimensionada en formato comun JPG
        ruta_jpg = os.path.join(ruta_destino, f'{nombre_sin_ext}.jpg')
        cv2.imwrite(ruta_jpg, imagen_redimensionada)

        # 5. Normalizar los valores de los pixeles (de 0-255 a 0.0-1.0)
        imagen_normalizada = imagen_redimensionada.astype(np.float32) / 255.0
        val_min = float(np.min(imagen_normalizada))
        val_max = float(np.max(imagen_normalizada))
        print(f'   Rango normalizado: {val_min:.3f} a {val_max:.3f}')

        # Guardar tensor normalizado en formato .npy
        ruta_npy = os.path.join(ruta_destino, f'{nombre_sin_ext}.npy')
        np.save(ruta_npy, imagen_normalizada)

        # 6. Evaluar automaticamente los criterios establecidos
        dimensiones_correctas = (imagen_redimensionada.shape[0] == ALTO_DESTINO and imagen_redimensionada.shape[1] == ANCHO_DESTINO)
        rango_correcto = (val_min >= 0.0 and val_max <= 1.0)
        archivos_guardados = os.path.isfile(ruta_jpg) and os.path.isfile(ruta_npy)

        if dimensiones_correctas and rango_correcto and archivos_guardados:
            estado = 'APROBADA'
            imagenes_aprobadas += 1
            print('   Evaluacion: APROBADA\n')
        else:
            estado = 'REVISAR'
            print('   Evaluacion: REVISAR\n')

        muestras_visuales.append((categoria, nombre_sin_ext, f'{ancho_orig}x{alto_orig}', estado, imagen_redimensionada))

        # 7. Registrar fila en el reporte
        reporte.append([
            categoria, nombre_archivo, 'OK', ancho_orig, alto_orig,
            ANCHO_DESTINO, ALTO_DESTINO, round(val_min, 3), round(val_max, 3), estado
        ])

# 8. Generar el reporte en formato CSV
ruta_reporte = os.path.join(carpeta_resultados, 'reporte_preparacion.csv')
with open(ruta_reporte, 'w', newline='', encoding='utf-8') as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow([
        'Categoria', 'Archivo original', 'Lectura',
        'Ancho original', 'Alto original', 'Ancho preparado', 'Alto preparado',
        'Valor minimo norm.', 'Valor maximo norm.', 'Evaluacion'
    ])
    escritor.writerows(reporte)

# 9. Generar evidencia grafica consolidada de las imagenes preparadas
if muestras_visuales:
    cols = 5
    rows = (len(muestras_visuales) + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=(15, 3.6 * rows))
    fig.suptitle('UIII Act 6: Imagenes Preparadas (224x224) y Normalizadas\nAlumno: Marco Morquecho | NC: 1440 | Lista: 43 (Trompeta y Trombon)', fontsize=13, fontweight='bold')
    axes_flat = np.array(axes).reshape(-1)
    for idx, ax in enumerate(axes_flat):
        if idx < len(muestras_visuales):
            cat_m, nom_m, dim_o, est_m, img_m = muestras_visuales[idx]
            ax.imshow(cv2.cvtColor(img_m, cv2.COLOR_BGR2RGB))
            ax.set_title(f'{nom_m}.jpg\n{dim_o} -> 224x224 [{est_m}]', fontsize=9, fontweight='bold')
        ax.axis('off')
    plt.tight_layout(rect=[0, 0, 1, 0.91])
    plt.savefig(os.path.join(carpeta_resultados, 'comparativa_preparacion-1440.png'), dpi=150)
    plt.close()

# 10. Resumen final en consola
print('=' * 50)
print('RESUMEN DE LA PRACTICA - MARCO MORQUECHO (NC: 1440)')
print('=' * 50)
print(f'Imagenes procesadas: {imagenes_procesadas}')
print(f'Imagenes aprobadas:  {imagenes_aprobadas}')
print(f'Imagenes a revisar:  {imagenes_procesadas - imagenes_aprobadas}')
print(f'Reporte guardado en: {ruta_reporte}')
print('PRACTICA TERMINADA EXITOSAMENTE')

# ===========================================================================
# Alumno: Marco Morquecho | NC: 1440 | Lista: 43 (Trompeta y Trombon)
# Fin del archivo p4-preparacion-img-1440.py
# ===========================================================================
