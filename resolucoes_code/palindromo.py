palavra  = input("Digite a sua palavra:").strip().lower()
palavra_invertida = palavra[::-1]

if palavra == palavra_invertida:
    print("Essa palavra é um palindromo")
else:
    print("Essa palavra não é um palíndromo.")