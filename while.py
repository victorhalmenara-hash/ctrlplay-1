
número = 0
while número < 10:
    número += 1
    if número == 3:
        continue
    if número == 5:
        pass
    if número == 8:
        break
    print(número)
num = int(input("Digite o número para a tabuada: "))
for i in range(1,11):
    resultado = num * i
print(f"{num} x {i} = {resultado}")
