# Vamos solicitar como entrada dois números e depois vamos realizar uma operação simples entre eles.
numero_1 = int(input("Digite o seu primeiro número: "))
numero_2 = int(input("Digite o seu segundo número:"))

soma = numero_1 + numero_2
print(f"O resultado da soma entre ambos os números é: {soma}")
subtracao = numero_1 - numero_2
print(f"O resultado da subtração entre ambos os números é: {subtracao}")
multiplicacao = numero_1 * numero_2
print(f"O resultado da multiplicação entre ambos os números é: {multiplicacao}")
divisao = None
if numero_2 != 0:
    divisao = numero_1 / numero_2
else:
    print("Não é possível dividir por zero.")
    divisao = None
if divisao is not None:
    print(f"O resultado da divisão entre ambos os números é: {divisao}")