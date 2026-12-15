print("continue en for:")
for numero in range(1, 6):
    if numero == 3:
        continue
    print(numero)

print("continue en while:")
numero = 0
while numero < 5:
    numero += 1
    if numero == 3:
        continue
    print(numero)
    
