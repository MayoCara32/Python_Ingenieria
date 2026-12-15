valor = 0
objetivo = 10
pasos = 0
maximo_pasos = 4

while valor < objetivo and pasos < maximo_pasos:
    valor += 2
    pasos += 1

print("Valor final:", valor)
print("Pasos:", pasos)

if valor >= objetivo:
    print("Objetivo alcanzado")
else:
    print("Se agotó el máximo de pasos")