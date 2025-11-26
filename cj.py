def calcular_juros(valor, taxa, meses):
    """
    Calcula o valor final de um investimento com juros simples.
    Ideal para saber quanto seu dinheiro rende após alguns meses.
    """
    return valor + (valor * taxa * meses)

valor_inicial = 1000
taxa_juros = 0.02  
meses = 6

resultado = calcular_juros(valor_inicial, taxa_juros, meses)
print("Valor final:", resultado)
