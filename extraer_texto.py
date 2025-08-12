import easyocr
import os

# Crea lector para español
reader = easyocr.Reader(['es'])  # Usa ['en'] para inglés
# Ruta de la carpeta donde están las imágenes
carpeta_imagenes = 'data'
# Recorre cada archivo en la carpeta
for nombre_archivo in os.listdir(carpeta_imagenes):
    ruta_imagen = os.path.join(carpeta_imagenes, nombre_archivo)

    # Verifica que sea una imagen
    if nombre_archivo.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff')):
        print(f"\n🖼️ Analizando: {nombre_archivo}")
        # Extrae texto con EasyOCR
        resultados = reader.readtext(ruta_imagen)
        # Imprime los textos encontrados
        if resultados:
            for _, texto, conf in resultados:
                print(f"📝 Texto: {texto} (Confianza: {conf:.2f})")
        else:
            print("🚫 No se detectó texto.")