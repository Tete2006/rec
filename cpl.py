def calorias_por_refeicao(prato, quantidade):
    """
    Calcula as calorias totais de uma refeição.
    prato: nome do prato (str)
    quantidade: porções consumidas (int ou float)
    """

    calorias = {
        "arroz": 130,     
        "feijao": 110,
        "frango": 165,
        "salada": 50,
        "massa": 220
    }

    print("Tabela de calorias por porção:")
    for item, cal in calorias.items():
        print(f"- {item.capitalize()}: {cal} calorias")
    
    if prato.lower() not in calorias:
            return "Prato não encontrado na tabela."

    total = calorias[prato.lower()] * quantidade
    return total

prato_escolhido = "frango"
porcoes = 2

resultado = calorias_por_refeicao(prato_escolhido, porcoes)
print(f"Calorias totais: {resultado}")


