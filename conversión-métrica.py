# Paso 1: Solicitar al usuario que ingrese las medidas de la pieza del mueble en cms 

medida_en_cms =float(input("Por favor, ingresar las medidas de las piezas del mueble (en cm): "))

# Paso 2: Convertir las medidas de centímetros a pulgadas 

medida_pulgadas = medida_en_cms/ 2.54

# Paso 3: Mostrar las medidas en pulgadas al usuario.

print("Las medidas en pulgadas de las piezas ingresadas son: ", medida_pulgadas)