import tkinter
from tkinter import Tk, Label, Button, Entry, filedialog
import ProceImg as pi
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageTk


def subir_imagen():
    global MiImagen, imagen_original
    ruta = filedialog.askopenfilename(
        title="Selecciona una imagen",
        filetypes=[("Archivos de imagen", "*.jpg *.jpeg *.png *.gif *.bmp")]
    )
    if ruta:
        imagen = Image.open(ruta)
        imagen = imagen.resize((300, 300))  # Ajustar tamaño si deseas
        imagen_tk = ImageTk.PhotoImage(imagen)
        etiqueta.config(image=imagen_tk)
        etiqueta.image = imagen_tk  # Necesario para que no se elimine la referencia

        # Mostrar la ruta local
        etiqueta_ruta.config(text=f"Ruta: {ruta}")

        MiImagen = np.array(plt.imread(ruta))  # Una vez subida, puedo usarla como global para las funciones de procesamiento
        imagen_original = imagen

#subir otra imagen para la fusion

def subir_imagen2():
    global MiImagen2, imagen_original2
    ruta = filedialog.askopenfilename(
        title="Selecciona una imagen",
        filetypes=[("Archivos de imagen", "*.jpg *.jpeg *.png *.gif *.bmp")]
    )
    if ruta:
        imagen = Image.open(ruta)
        imagen = imagen.resize((300, 300))  # Ajustar tamaño si deseas
        imagen_tk = ImageTk.PhotoImage(imagen)
        etiqueta.config(image=imagen_tk)
        etiqueta.image = imagen_tk  # Necesario para que no se elimine la referencia

        # Mostrar la ruta local
        etiqueta_ruta.config(text=f"Ruta: {ruta}")

        MiImagen2 = np.array(plt.imread(ruta))  # Una vez subida, puedo usarla como global para las funciones de procesamiento
        imagen_original2 = imagen

def fusionar_imagenes():
    global MiImagen, imagen_fusion
    ruta = filedialog.askopenfilename(
        title="Selecciona la segunda imagen para fusionar",
        filetypes=[("Archivos de imagen", "*.jpg *.jpeg *.png *.gif *.bmp")]
    )
    if ruta:
        imagen2 = Image.open(ruta).resize((MiImagen.shape[1], MiImagen.shape[0]))  # Redimensiona igual que la original
        imagen2_np = np.array(imagen2) / 255.0  # Normaliza
        imagen1_np = MiImagen / 255.0  # Normaliza la imagen original

        fusion = pi.Fusionar_Imagenes(imagen1_np, imagen2_np)
        imagen_fusion = (fusion * 255).astype(np.uint8)  # Vuelve a rango 0-255 para mostrar

        imagen_pil = Image.fromarray(imagen_fusion)
        imagen_pil = imagen_pil.resize((300, 300))
        imagen_tk = ImageTk.PhotoImage(imagen_pil)

        etiqueta.config(image=imagen_tk)
        etiqueta.image = imagen_tk
        etiqueta_ruta.config(text="Imagen fusionada correctamente")

def ajustar_brillo():
    # Obtener el valor del factor de brillo ingresado en el Entry
    try:
        factor_brillo = float(entry_brillo.get())
        if factor_brillo < 0:
            etiqueta_ruta.config(text="El factor de brillo debe ser positivo.")
        else:
            # Llamar a la función que ajusta el brillo con el factor ingresado
            print("Ajustando brillo con factor:", factor_brillo)  # Depuración
            MiImagen_modificada = pi.Brillo_Factor_ajuste(MiImagen, factor_brillo)
            
            # Asegúrate de que la imagen es del tipo correcto
            MiImagen_modificada = np.clip(MiImagen_modificada, 0, 255).astype(np.uint8)
            print("Imagen modificada:", MiImagen_modificada.shape)  # Depuración

            etiqueta_ruta.config(text=f"Brillo ajustado con factor {factor_brillo}")

            # Convertir la imagen ajustada a formato PIL y mostrarla
            imagen_modificada = Image.fromarray(MiImagen_modificada)  # Convertimos el array a imagen
            imagen_modificada_tk = ImageTk.PhotoImage(imagen_modificada)

            # Actualizar la imagen en el Label
            etiqueta.config(image=imagen_modificada_tk)
            etiqueta.image = imagen_modificada_tk  # Guardar la referencia para evitar que se pierda
            print("Imagen actualizada en la interfaz")  # Depuración

            # Forzar una actualización visual (opcional)
            ventana.update_idletasks()

    except ValueError:
        etiqueta_ruta.config(text="Por favor ingresa un valor numérico válido.")

#------------------------------------

def ajustar_contraste():
    # Obtener el valor del factor de brillo ingresado en el Entry
    try:
        factor_contraste = float(entry_contraste.get())
        if factor_contraste < -150:
            etiqueta_ruta.config(text="El factor de contraste debe ser entre -150 y 150.")
        else:
            # Llamar a la función que ajusta el brillo con el factor ingresado
            print("Ajustando contraste con factor:", factor_contraste)  # Depuración
            MiImagen_modificada = pi.Brillo_Factor_ajuste(MiImagen, factor_contraste)
            
            # Asegúrate de que la imagen es del tipo correcto
            MiImagen_modificada = np.clip(MiImagen_modificada, 0, 255).astype(np.uint8)
            print("Imagen modificada:", MiImagen_modificada.shape)  # Depuración

            etiqueta_ruta.config(text=f"Contraste ajustado con factor {factor_contraste}")

            # Convertir la imagen ajustada a formato PIL y mostrarla
            imagen_modificada = Image.fromarray(MiImagen_modificada)  # Convertimos el array a imagen
            imagen_modificada_tk = ImageTk.PhotoImage(imagen_modificada)

            # Actualizar la imagen en el Label
            etiqueta.config(image=imagen_modificada_tk)
            etiqueta.image = imagen_modificada_tk  # Guardar la referencia para evitar que se pierda
            print("Imagen actualizada en la interfaz")  # Depuración

            # Forzar una actualización visual (opcional)
            ventana.update_idletasks()

    except ValueError:
        etiqueta_ruta.config(text="Por favor ingresa un valor numérico válido.")


def volver_original():
    # Convertir la imagen ajustada a formato PIL y mostrarla
    imagen_modificada = Image.fromarray(MiImagen)  # Convertimos el array a imagen
    imagen_modificada_tk = ImageTk.PhotoImage(imagen_modificada)

    # Actualizar la imagen en el Label
    etiqueta.config(image=imagen_modificada_tk)
    etiqueta.image = imagen_modificada_tk  # Guardar la referencia para evitar que se pierda
    print("Imagen actualizada en la interfaz")  # Depuración
    # Forzar una actualización visual (opcional)
    ventana.update_idletasks()    
#--------------------------------------------------------------------------------------
def invertir_colores():
    try:
        # Normalizar la imagen si está en rango 0-255
        img_norm = MiImagen.astype(np.float32)
        if img_norm.max() > 1:
            img_norm /= 255.0

        # Invertir colores usando la función de la librería
        img_invertida = pi.InvertirColores(img_norm)

        # Escalar de nuevo a 0-255 y convertir a uint8
        img_invertida = np.clip(img_invertida * 255, 0, 255).astype(np.uint8)

        # Mostrar la imagen invertida
        imagen_modificada = Image.fromarray(img_invertida)
        imagen_modificada_tk = ImageTk.PhotoImage(imagen_modificada)

        etiqueta.config(image=imagen_modificada_tk)
        etiqueta.image = imagen_modificada_tk
        etiqueta_ruta.config(text="Colores invertidos correctamente.")
        ventana.update_idletasks()
    except Exception as e:
        etiqueta_ruta.config(text=f"Error al invertir colores: {e}")


#------------------------------------------------------------
#------------------------------------------------------------
def convertir_a_grises_average():
    global MiImagen
    if MiImagen is not None:
        imagen_gris = pi.escala_grises_average(MiImagen)
        imagen_pil = Image.fromarray(imagen_gris)
        imagen_pil = imagen_pil.resize((300, 300))
        imagen_tk = ImageTk.PhotoImage(imagen_pil)

        etiqueta.config(image=imagen_tk)
        etiqueta.image = imagen_tk
        etiqueta_ruta.config(text="Imagen convertida a escala de grises (promedio)")
    else:
        etiqueta_ruta.config(text="Primero debes cargar una imagen")

#------------------------------------------------------------
def mostrar_capa_roja():
    try:
        capa = pi.Retornar_Capa_Roja(MiImagen)
        capa_img = Image.fromarray(np.clip(capa * 255, 0, 255).astype(np.uint8))
        capa_tk = ImageTk.PhotoImage(capa_img)
        etiqueta.config(image=capa_tk)
        etiqueta.image = capa_tk
        etiqueta_ruta.config(text="Capa Roja mostrada.")
    except Exception as e:
        etiqueta_ruta.config(text=f"Error: {e}")

def mostrar_capa_verde():
    try:
        capa = pi.Retornar_Capa_Verde(MiImagen)
        capa_img = Image.fromarray(np.clip(capa * 255, 0, 255).astype(np.uint8))
        capa_tk = ImageTk.PhotoImage(capa_img)
        etiqueta.config(image=capa_tk)
        etiqueta.image = capa_tk
        etiqueta_ruta.config(text="Capa Verde mostrada.")
    except Exception as e:
        etiqueta_ruta.config(text=f"Error: {e}")

def mostrar_capa_azul():
    try:
        capa = pi.Retornar_Capa_Azul(MiImagen)
        capa_img = Image.fromarray(np.clip(capa * 255, 0, 255).astype(np.uint8))
        capa_tk = ImageTk.PhotoImage(capa_img)
        etiqueta.config(image=capa_tk)
        etiqueta.image = capa_tk
        etiqueta_ruta.config(text="Capa Azul mostrada.")
    except Exception as e:
        etiqueta_ruta.config(text=f"Error: {e}")

def mostrar_capa_cyan():
    try:
        capa = pi.Retornar_Capa_Cyan(MiImagen)
        capa_img = Image.fromarray(np.clip(capa * 255, 0, 255).astype(np.uint8))
        capa_tk = ImageTk.PhotoImage(capa_img)
        etiqueta.config(image=capa_tk)
        etiqueta.image = capa_tk
        etiqueta_ruta.config(text="Capa Cyan mostrada.")
    except Exception as e:
        etiqueta_ruta.config(text=f"Error: {e}")

#---------------------------
def mostrar_capa_amarilla():
    try:
        capa = pi.Retornar_Capa_Amarillo(MiImagen)
        capa_img = Image.fromarray(np.clip(capa * 255, 0, 255).astype(np.uint8))
        capa_tk = ImageTk.PhotoImage(capa_img)
        etiqueta.config(image=capa_tk)
        etiqueta.image = capa_tk
        etiqueta_ruta.config(text="Capa Amarilla mostrada.")
    except Exception as e:
        etiqueta_ruta.config(text=f"Error: {e}")
#-------------------------------------------------------------------------------------
def mostrar_capa_magenta():
    try:
        capa = pi.Retornar_Capa_Magenta(MiImagen)
        capa_img = Image.fromarray(np.clip(capa * 255, 0, 255).astype(np.uint8))
        capa_tk = ImageTk.PhotoImage(capa_img)
        etiqueta.config(image=capa_tk)
        etiqueta.image = capa_tk
        etiqueta_ruta.config(text="Capa Magenta mostrada.")
    except Exception as e:
        etiqueta_ruta.config(text=f"Error: {e}")
# ------------------------------------------------------------------------------------
# 
# ---------------------------------------------------------
def aplicar_rotacion():
    try:
        angulo = float(entry_angulo.get())

        rotada = pi.rotateImg(MiImagen, angulo)

        # Convertir a 0-255 si está normalizada
        if rotada.max() <= 1.0:
            rotada = (rotada * 255).astype(np.uint8)

        imagen_modificada = Image.fromarray(rotada)
        imagen_tk = ImageTk.PhotoImage(imagen_modificada)

        etiqueta.config(image=imagen_tk)
        etiqueta.image = imagen_tk
        etiqueta_ruta.config(text=f"Imagen rotada {angulo}°")
        ventana.update_idletasks()

    except ValueError:
        etiqueta_ruta.config(text="Por favor ingresa un ángulo válido.")
    except Exception as e:
        etiqueta_ruta.config(text=f"Error al rotar la imagen: {e}")

#--------------------------------------------------------------------------------------
def aplicar_zoom():
    try:
        factor = int(slider_zoom_auto.get())

        if MiImagen is None:
            etiqueta_ruta.config(text="Primero debes subir una imagen.")
            return

        imagen_zoom = pi.zoom_corregido(MiImagen, zoom_factor=factor)

        imagen_modificada = Image.fromarray(imagen_zoom)
        imagen_tk = ImageTk.PhotoImage(imagen_modificada)

        etiqueta.config(image=imagen_tk)
        etiqueta.image = imagen_tk
        etiqueta_ruta.config(text=f"Zoom centrado aplicado (x{factor})")
        ventana.update_idletasks()

    except Exception as e:
        etiqueta_ruta.config(text=f"Error al aplicar zoom centrado: {e}")

#--------------------------------------------------------------------------------------
def aplicar_recorte():
    try:
        x0 = int(entry_x_inicio.get())
        y0 = int(entry_y_inicio.get())
        x1 = int(entry_x_fin.get())
        y1 = int(entry_y_fin.get())

        if x1 <= x0 or y1 <= y0:
            etiqueta_ruta.config(text="Los valores finales deben ser mayores que los iniciales.")
            return

        imagen_recortada = pi.recortar_imagen(MiImagen, x0, y0, x1, y1)

        if imagen_recortada.max() <= 1.0:
            imagen_recortada = (imagen_recortada * 255).astype(np.uint8)

        imagen_modificada = Image.fromarray(imagen_recortada)
        imagen_modificada_tk = ImageTk.PhotoImage(imagen_modificada)

        etiqueta.config(image=imagen_modificada_tk)
        etiqueta.image = imagen_modificada_tk
        etiqueta_ruta.config(text=f"Imagen recortada de ({x0},{y0}) a ({x1},{y1})")
        ventana.update_idletasks()
    except ValueError:
        etiqueta_ruta.config(text="Por favor ingresa valores numéricos válidos.")
    except Exception as e:
        etiqueta_ruta.config(text=f"Error al recortar: {e}")

#---------------------------------------------------------------------------------------
ventana = Tk()
ventana.geometry("1024x640")
ventana.title("Editor de Imagenes")
#------------------------------------------------------------------------------------------------------
# Crear marcos laterales
frame_izquierdo = tkinter.Frame(ventana)
frame_izquierdo.pack(side="left", padx=10, pady=10)

frame_derecho = tkinter.Frame(ventana)
frame_derecho.pack(side="right", padx=10, pady=10)

frame_centro = tkinter.Frame(ventana)
frame_centro.pack(side="left", expand=True, fill="both")

lbl = Label(frame_centro, text="Bienvenido a nuestro editor de imagenes!")
lbl.pack()

etiqueta = Label(frame_centro)
etiqueta.pack(expand=True, anchor='center', pady=20)

etiqueta_ruta = Label(frame_centro, text="Ruta: ")
etiqueta_ruta.pack(expand=True, anchor='center', pady=20)

#------------------------------------------------------------------------------------------------------

#------------------------------------------------------------------------------------------------------

#------------------------------------------------------------------------------------------------------
btn_subir_imagen = Button(frame_izquierdo, text="Subir imagen", command=subir_imagen)
btn_subir_imagen.pack(pady=5)

btn_subir_imagen2 = Button(frame_izquierdo, text="Subir segunda imagen", command=subir_imagen2)
btn_subir_imagen2.pack(pady=5)

btn_fusionar = Button(frame_izquierdo, text = "Fusionar Imagen 1 e Imagen 2", command=fusionar_imagenes)
btn_fusionar.pack(pady=5)

btn_brillo = Button(frame_izquierdo, text="Brillo", command=ajustar_brillo)
btn_brillo.pack(pady=5)

entry_brillo = Entry(frame_izquierdo)
entry_brillo.pack(pady=5)

btn_contraste = Button(frame_izquierdo, text="Contraste", command=ajustar_contraste)
btn_contraste.pack(pady=5)

entry_contraste = Entry(frame_izquierdo)
entry_contraste.pack(pady=5)

btn_invertircolores = Button(frame_izquierdo, text="Invertir colores", command=invertir_colores)
btn_invertircolores.pack(pady=5)

boton_grises_avg = Button(frame_izquierdo, text="Escala de grises (promedio)", command=convertir_a_grises_average)
boton_grises_avg.pack(pady=5)

btn_volver_original = Button(frame_izquierdo, text="Original", command=volver_original)
btn_volver_original.pack(pady=5)

btn_roja = Button(frame_izquierdo, text="Capa Roja", command=mostrar_capa_roja)
btn_roja.pack(pady=5)

btn_verde = Button(frame_izquierdo, text="Capa Verde", command=mostrar_capa_verde)
btn_verde.pack(pady=5)

btn_azul = Button(frame_izquierdo, text="Capa Azul", command=mostrar_capa_azul)
btn_azul.pack(pady=5)

btn_cyan = Button(frame_izquierdo, text="Capa Cyan", command=mostrar_capa_cyan)
btn_cyan.pack(pady=5)

btn_amarillo = Button(frame_izquierdo, text="Capa Amarilla", command=mostrar_capa_amarilla)
btn_amarillo.pack(pady=5)

btn_magenta = Button(frame_izquierdo, text="Capa Magenta", command=mostrar_capa_magenta)
btn_magenta.pack(pady=5)

btn_rotar = Button(frame_derecho, text="Rotar", command=aplicar_rotacion)
btn_rotar.pack(pady=5)
Label(frame_derecho, text="ingrese el valor del angulo en grados").pack()
entry_angulo = Entry(frame_derecho)
entry_angulo.pack(pady=5)

Label(frame_derecho, text="Zoom Slider").pack(pady=1)

slider_zoom_auto = tkinter.Scale(frame_derecho, from_=1, to=20, orient="horizontal", label="Nivel Zoom (x)", command=lambda val: aplicar_zoom())
slider_zoom_auto.set(5)
slider_zoom_auto.pack(pady=5)

btn_recortar = Button(frame_derecho, text="Recortar", command=aplicar_recorte)
btn_recortar.pack(pady=5)

Label(frame_derecho, text="x0 (inicio):").pack()
entry_x_inicio = Entry(frame_derecho)
entry_x_inicio.pack(pady=2)

Label(frame_derecho, text="y0 (inicio):").pack()
entry_y_inicio = Entry(frame_derecho)
entry_y_inicio.pack(pady=2)

Label(frame_derecho, text="x1 (fin):").pack()
entry_x_fin = Entry(frame_derecho)
entry_x_fin.pack(pady=2)

Label(frame_derecho, text="y1 (fin):").pack()
entry_y_fin = Entry(frame_derecho)
entry_y_fin.pack(pady=2)

btn_salir = Button(frame_derecho, text="Salir", command=ventana.destroy)
btn_salir.pack(pady=10)

ventana.mainloop()




