#solución del reto 3
#Uso de condicionales
#Un motor se debe de prender a las siguientes espc:
"""
• El nivel del depósito debe ser menor al 90 %.
• La temperatura del motor debe ser menor a 70 °C.
• Debe haber suministro eléctrico.

"""
nivel = int(input("Que nivel tiene la bomba?: "))
nrg = int(input("Nivel de energia de la bomba es (0 o 1): "))
temp = int(input("La temperatura de la bomba es: "))

if (nivel < 90) and temp < 70 and nrg == 1:
    print("Enendiendo el motor")
elif nivel >= 90:
    print("El nivel es muy alto")
elif temp >= 70:
    print("La temperatura es muy alta")
elif nrg == 0:
    print("No hay suministro electrico")


