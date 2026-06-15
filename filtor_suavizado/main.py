# Importar la ventana de Tkinter y el selector de archivos
from tkinter import Tk, filedialog
# Importar OpenCV para el procesamiento de imágenes
import cv2
# Importar NumPy para el manejo de matrices
import numpy as np

# Ocultar la ventana principal de Tkinter para que solo se vea el selector de archivos
Tk().withdraw()

# Abrir el explorador de archivos para que el usuario seleccione una imagen y guardar su ruta
ruta = filedialog.askopenfilename()

# Leer la imagen desde la ruta seleccionada usando OpenCV (en formato BGR)
imagen = cv2.imread(ruta)

# Obtener las dimensiones de la imagen: alto, ancho y la cantidad de canales de color (3 para BGR)
alto, ancho, canales = imagen.shape

# Crear una matriz vacía del mismo tamaño y tipo que la original, llena de ceros (negra)
suavizada = np.zeros_like(imagen)

# Recorrer las filas evitando los bordes externos (de la fila 1 hasta alto - 2)
for y in range(1, alto - 1):
    # Recorrer las columnas evitando los bordes externos (de la columna 1 hasta ancho - 2)
    for x in range(1, ancho - 1):

        # Inicializar los acumuladores para sumar los valores de los píxeles vecinos
        suma_azul = 0
        suma_verde = 0
        suma_rojo = 0

        # Recorrer las filas del vecindario de 3x3 (desplazamientos de -1, 0, 1)
        for j in range(-1, 2):
            # Recorrer las columnas del vecindario de 3x3 (desplazamientos de -1, 0, 1)
            for i in range(-1, 2):

                # Sumar los valores del canal Azul (0), Verde (1) y Rojo (2) de los 9 píxeles
                # Se convierten a int para evitar problemas de desbordamiento de memoria (overflow)
                suma_azul += int(imagen[y+j, x+i, 0])
                suma_verde += int(imagen[y+j, x+i, 1])
                suma_rojo += int(imagen[y+j, x+i, 2])

        # Calcular el promedio de cada canal dividiendo la suma entre 9 (operador // para división entera)
        # Asignar el nuevo color promediado al píxel central en la imagen de salida
        suavizada[y, x] = [
            suma_azul // 9,
            suma_verde // 9,
            suma_rojo // 9
        ]

# Redimensionar la imagen original a un tamaño fijo de 800x600 para que quepa en la pantalla
vista_original = cv2.resize(imagen, (800, 600))
# Redimensionar la imagen suavizada al mismo tamaño fijo de 800x600
vista_suavizada = cv2.resize(suavizada, (800, 600))

# Mostrar la imagen original en una ventana llamada "Original"
cv2.imshow("Original", vista_original)
# Mostrar la imagen con el filtro de desenfoque aplicado en una ventana llamada "Suavizada"
cv2.imshow("Suavizada", vista_suavizada)

# Esperar a que el usuario presione cualquier tecla para continuar
cv2.waitKey(0)
# Cerrar y destruir todas las ventanas abiertas por OpenCV para liberar memoria
cv2.destroyAllWindows()