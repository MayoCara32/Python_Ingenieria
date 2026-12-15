medicion = {"equipo": "Bomba A", "valor": 3.0}
medicion["valor"] = 3.1
medicion["unidad"] = "L/s"

print(medicion["equipo"])
print("Existe unidad:", "unidad" in medicion)

for clave in medicion:
    print(clave, medicion[clave])