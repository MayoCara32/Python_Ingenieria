print("break en for:")
for numero in range(1, 6):
    if numero == 3:
        break
    print(numero)

print("break en while:")
numero = 1
while numero <= 5:
    if numero == 3:
        break
    print(numero)
    numero += 1

print("El programa continúa después de los ciclos")
