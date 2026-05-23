import os

# Ruta completa
ruta = r"C:\Users\Miguel\Documents\logs"

# Nombre y apellido
nombre = "miguel"
apellido = "navarro"

# Contador
contador = 1

# Recorrer archivos
for archivo in os.listdir(ruta):

    if archivo.endswith(".log"):

        nuevo_nombre = f"{nombre}_{apellido}_{contador}.log"

        ruta_actual = os.path.join(ruta, archivo)
        nueva_ruta = os.path.join(ruta, nuevo_nombre)

        os.rename(ruta_actual, nueva_ruta)

        print(f"{archivo} -> {nuevo_nombre}")

        contador += 1