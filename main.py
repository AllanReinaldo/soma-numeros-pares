inicio = int(input("Digite o início do intervalo: "))
fim = int(input("Digite o fim do intervalo: "))

soma = 0
tem_par = False

if inicio > fim:
    inicio, fim = fim, inicio

for numero in range(inicio, fim + 1):
    if numero % 2 == 0:
        soma += numero
        tem_par = True
else:
    if not tem_par:
        print("Não há números pares no intervalo.")

print(f"Soma dos números pares: {soma}")