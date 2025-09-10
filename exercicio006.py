def situacao(valor1, valor2, valor3):
    media = (valor1 + valor2 + valor3)
    if media >= 1000:
        return "Caro"
    else:
        return "Barato"
    
valor1 = float(input("Digite o primeiro valor:"))
valor2 = float(input("Digite o segunda valor:"))
valor3 = float(input("Digite o terceira valor:"))
    
resultado = situacao(valor1, valor2, valor3)
print(f"O Produto é {resultado}.")
