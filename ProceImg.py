#Clase 27 febrero
#Revisar los pdf o ppt que comparta el profesor, lo de matrices
#poner nombre a la libreria
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image

def CapaImg(img: np.array, capa: int) -> np.array:
    img_copia = np.zeros_like(img)
    img_copia[..., capa] = img[..., capa]
    return img_copia

def BrilloImg(img:np.array, Brillo:int)->np.array:
    #nombre brillo
    Copiaimg:np.array=np.copy(img)
    return (Copiaimg + Brillo)

def AjusteCanal(img:np.array, brillo:float, capa:int)->np.array:  
    #ajuste canal
    Copiaimg:np.array=np.copy(img)
    Copiaimg[:,:,capa]=Copiaimg[:,:,capa]+brillo
    return Copiaimg

def Contraste(img:np.array, contraste:float,tipo:int):
    if(tipo==0):
        img= contraste*np.log10(1+img)
    else:
        img= contraste*np.exp(img-1)
    return img


def Retornar_Capa_Roja(imagen: np.array) -> np.array:
    return CapaImg(imagen, 0)  # 0 = rojo

def Retornar_Capa_Verde(imagen: np.array) -> np.array:
    return CapaImg(imagen, 1)  # 1 = verde

def Retornar_Capa_Azul(imagen: np.array) -> np.array:
    return CapaImg(imagen, 2)  # 2 = azul

def Retornar_Capa_Cyan(imagen: np.array) -> np.array:
    verde = CapaImg(imagen, 1)
    azul = CapaImg(imagen, 2)
    return verde + azul  # Suma de las dos capas

def Retornar_Capa_Magenta(imagen: np.array) -> np.array:
    # Magenta = Rojo + Azul (se apagan los verdes)
   #roja = AjusteCanal(imagen, 100, 0)  # Aumentar rojo
    roja = CapaImg(imagen,0)
    magenta = AjusteCanal(roja, 100, 2)  # Aumentar azul
    return magenta

def Retornar_Capa_Amarillo(imagen: np.array) -> np.array:
    # Amarillo = Rojo + Verde (se apagan los azules)
    verde = CapaImg(imagen, 1)  # Aumentar verde
    
    amarillo = AjusteCanal(verde, 100, 0)  # Aumentar rojo
    return amarillo



def InvertirColores(img: np.array) -> np.array:
    return 1 - img  # Restar cada valor de 1 para invertir los colores


def convertir_a_grises(imagen: np.array) -> np.array:
    """
    Convierte una imagen RGB a escala de grises usando Pillow.
    Acepta imágenes normalizadas entre 0-1 o en rango 0-255.
    """
    if imagen.max() <= 1.0:
        imagen = (imagen * 255).astype(np.uint8)

    imagen_gris = Image.fromarray(imagen).convert('L')  # L = escala de grises
    return np.array(imagen_gris).astype(np.float32) / 255.0  # Devuelve normalizada



def Brillo_Factor_ajuste (MiImagen, Factor_Brillo):
    Imagen_Brillo = BrilloImg(MiImagen, Factor_Brillo)
    return Imagen_Brillo
    """
    plt.subplot(1, 2, 1)
    plt.imshow(MiImagen)
    plt.axis(False)
    plt.title("Imagen Original")

    plt.subplot(1, 2, 2)
    plt.imshow(Imagen_Brillo)
    plt.title("Imagen con factor brillo")
    plt.axis(False)
    plt.show()
    """

def factor_contraste (MiImagen, Factor_Contraste):
    tipo_contraste = 0
    Imagen_contrastada = Contraste(MiImagen, Factor_Contraste, tipo_contraste)
    return Imagen_contrastada

def zoom(imagen,x0,x1,y0,y1):
    ImgRecorte = imagen[x0:x1, y0:y1]
    return ImgRecorte

def Binarizar(imagen):
    Gris = (imagen[:,:,0]+imagen[:,:,1]+imagen[:,:,2])/3
    umbral = 0.5
    ImgBin = (Gris > umbral)

    return ImgBin

def rotateImg(img: np.array, ang: float) -> np.array:
    """
    Rota una imagen RGB o en escala de grises en sentido antihorario por un ángulo en grados.
    """
    ang = np.radians(ang)

    if img.ndim == 2:
        return _rotar_gris(img, ang)
    elif img.ndim == 3:
        canales_rotados = [_rotar_gris(img[..., k], ang) for k in range(3)]
        return np.stack(canales_rotados, axis=-1)
    else:
        raise ValueError("Formato de imagen no compatible.")

def _rotar_gris(a: np.array, ang: float) -> np.array:
    n, m = a.shape
    cos_ang = np.cos(ang)
    sin_ang = np.sin(ang)
    c = int(round(n * np.abs(sin_ang) + m * np.abs(cos_ang)))
    d = int(round(n * np.abs(cos_ang) + m * np.abs(sin_ang)))

    b = np.zeros((c, d), dtype=a.dtype)

    cx = n // 2
    cy = m // 2
    ncx = c // 2
    ncy = d // 2

    for i in range(c):
        for j in range(d):
            x = i - ncx
            y = j - ncy
            iii = int(round(cx + x * cos_ang + y * sin_ang))
            jjj = int(round(cy - x * sin_ang + y * cos_ang))
            if 0 <= iii < n and 0 <= jjj < m:
                b[i, j] = a[iii, jjj]
    return b

def recortar_imagen(imagen: np.array, x_inicio: int, y_inicio: int, x_fin: int, y_fin: int) -> np.array:
    return imagen[y_inicio:y_fin, x_inicio:x_fin]

#--------------------------------------------------------------------------------------------
"""
# Ejemplo de uso
img = plt.imread('imagen.jpg')
if img.ndim == 3:
    img = np.dot(img[..., :3], [0.299, 0.587, 0.114])  # convertir a escala de grises

rotada = rotateImg(img, 45)
"""
def zoom(imagen: np.array, x0: int, x1: int, y0: int, y1: int) -> np.array:
    """
    Realiza un recorte tipo zoom de la imagen entre las coordenadas dadas.
    """
    return imagen[y0:y1, x0:x1]  # Nota: el orden es [filas, columnas] = [y, x]


def histograma(img):
    # Asegurar que los valores estén entre 0-255
    if img.max() <= 1.0:
        img = (img * 255).astype(np.uint8)

    # Separar canales
    R = img[..., 0]
    G = img[..., 1]
    B = img[..., 2]

    # Crear figura para mostrar los histogramas por canal
    plt.figure(figsize=(10, 6))

    # Histograma canal rojo
    plt.subplot(3, 1, 1)
    plt.hist(R.ravel(), bins=256, color='red', alpha=0.7)
    plt.title('Histograma del canal Rojo')
    plt.xlabel('Intensidad')
    plt.ylabel('Frecuencia')

    # Histograma canal verde
    plt.subplot(3, 1, 2)
    plt.hist(G.ravel(), bins=256, color='green', alpha=0.7)
    plt.title('Histograma del canal Verde')
    plt.xlabel('Intensidad')
    plt.ylabel('Frecuencia')

    # Histograma canal azul
    plt.subplot(3, 1, 3)
    plt.hist(B.ravel(), bins=256, color='blue', alpha=0.7)
    plt.title('Histograma del canal Azul')
    plt.xlabel('Intensidad')
    plt.ylabel('Frecuencia')

    plt.tight_layout()
    plt.show()

def Temp_Histo(ImagenTiff):
    D = np.double(ImagenTiff)
    TemMin = -40
    TemMax = 160
    NBits = 14
    MatrizCenti = np.array(((TemMax - TemMin) * D / 2**NBits + TemMin))  # Convierte los datos de la matriz en grados centígrados

    plt.subplot(1,2,1)
    plt.imshow(MatrizCenti, cmap=plt.cm.hot_r)  # Muestra la imagen con el mapa de color 'hot_r'
    # (Usado para imágenes termográficas, también puede usar 'hot' o 'jet')
    plt.title("Imagen Termografica")
    plt.colorbar(shrink=.92)  # Escala de barra en la imagen

    plt.subplot(1,2,2)
    plt.title("Histograma")
    hist, bins = np.histogram(MatrizCenti, np.arange(0, TemMax), density=True)  # np.histogram organiza los datos de la matriz en un arreglo que contiene los datos del histograma
    HistoTempeBar = np.int32(MatrizCenti.round())
    plt.hist(HistoTempeBar, 5, facecolor='red', alpha=0.5)  # Gráfica el histograma

    plt.show()

def convertir_a_celsius(ImagenTiff):
    D = np.double(ImagenTiff)
    TemMin = -40
    TemMax = 160
    NBits = 14
    MatrizCenti = ((TemMax - TemMin) * D / 2**NBits + TemMin)
    return MatrizCenti

def mostrar_temp_con_punto_maximo(ImagenTiff):
    # Convertir la imagen a grados Celsius
    D = np.double(ImagenTiff)
    TemMin = -40
    TemMax = 160
    NBits = 14
    MatrizCenti = ((TemMax - TemMin) * D / 2**NBits + TemMin)

    # Encontrar punto de temperatura máxima
    temp_max = np.max(MatrizCenti)
    coord_max = np.unravel_index(np.argmax(MatrizCenti), MatrizCenti.shape)
    x, y = coord_max[::-1]  # Invertimos para que sea (x, y)

    # Mostrar imagen termográfica
    fig, ax = plt.subplots()
    im = ax.imshow(MatrizCenti, cmap=plt.cm.hot_r)
    plt.title("Imagen Termográfica con Punto Máximo")
    plt.colorbar(im, shrink=.92)

    # Dibujar círculo magenta
    circ = patches.Circle((x, y), radius=10, color='magenta', fill=False, linewidth=2)
    ax.add_patch(circ)

    # Mostrar valor de temperatura (opcional)
    ax.text(x + 12, y, f'{temp_max:.2f} °C', color='magenta', fontsize=10, weight='bold')

    plt.show()

def mostrar_temp_con_punto_minimo(ImagenTiff):
    # Convertir la imagen a grados Celsius
    D = np.double(ImagenTiff)
    TemMin = -40
    TemMax = 160
    NBits = 14
    MatrizCenti = ((TemMax - TemMin) * D / 2**NBits + TemMin)

    # Encontrar punto de temperatura máxima
    temp_min = np.min(MatrizCenti)
    coord_min = np.unravel_index(np.argmin(MatrizCenti), MatrizCenti.shape)
    x, y = coord_min[::-1]  # Invertimos para que sea (x, y)

    # Mostrar imagen termográfica
    fig, ax = plt.subplots()
    im = ax.imshow(MatrizCenti, cmap=plt.cm.hot_r)
    plt.title("Imagen Termográfica con Punto Minimo")
    plt.colorbar(im, shrink=.92)

    # Dibujar círculo magenta
    circ = patches.Circle((x, y), radius=10, color='cyan', fill=False, linewidth=2)
    ax.add_patch(circ)

    # Mostrar valor de temperatura (opcional)
    ax.text(x + 12, y, f'{temp_min:.2f} °C', color='cyan', fontsize=10, weight='bold')

    plt.show()

#correciones

import numpy as np

def zoom_corregido(imagen, zoom_factor=5):
    """
    Aplica zoom sobre la región central de la imagen usando un factor dado.
    No requiere coordenadas.
    """
    alto, ancho = imagen.shape[:2]
    
    # Definir tamaño del recorte según el zoom_factor (más factor => más ampliación => menor área recortada)
    tam_recorte = max(10, int(min(alto, ancho) / zoom_factor))
    x0 = (ancho - tam_recorte) // 2
    x1 = x0 + tam_recorte
    y0 = (alto - tam_recorte) // 2
    y1 = y0 + tam_recorte

    recorte = imagen[y0:y1, x0:x1]

    if len(recorte.shape) == 2:
        zoomed = np.kron(recorte, np.ones((zoom_factor, zoom_factor)))
    else:
        zoomed = np.kron(recorte, np.ones((zoom_factor, zoom_factor, 1)))

    if zoomed.dtype != np.uint8:
        if zoomed.max() <= 1.0:
            zoomed = (zoomed * 255).astype(np.uint8)
        else:
            zoomed = zoomed.astype(np.uint8)

    return zoomed



def Fusionar_Imagenes(img1: np.array, img2: np.array) -> np.array:
    """
    Fusiona dos imágenes del mismo tamaño promediando sus valores.
    Las imágenes deben estar normalizadas (valores entre 0 y 1).
    """
    if img1.shape != img2.shape:
        raise ValueError("Las imágenes deben tener el mismo tamaño.")
    
    return (img1 + img2) / 2

def Mostrar_Fusion():
    imagen1 = np.array(plt.imread("fusion1.jpg")) / 255
    imagen2 = np.array(plt.imread("fusion2.jpg")) / 255

    imagen_fusionada = Fusionar_Imagenes(imagen1, imagen2)

    return imagen_fusionada

#----------------------------
#Escala grises corregida

def escala_grises_average(image):
    """
    Convierte una imagen a escala de grises utilizando la técnica de promedio (Average).
    
    Parámetros:
    image (numpy.ndarray): Imagen de entrada en formato RGB o BGR.
    
    Retorna:
    numpy.ndarray: Imagen convertida a escala de grises utilizando el promedio de los canales.
    """
    # Verificar si la imagen tiene 3 canales (RGB o BGR)
    if len(image.shape) == 3:
        # Promedio de las tres componentes de color (R, G, B) por cada píxel
        grises = np.mean(image, axis=2).astype(np.uint8)
    else:
        # Si la imagen ya está en escala de grises, solo la retornamos
        grises = image
    
    return grises
