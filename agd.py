def agenda(nome, telefone):
    """
    Retorna uma string formatada com nome e telefone.
    Ideal para criar sua agenda digital.
    """
    return f"Contato: {nome} - {telefone}"

nome_contato = "João"
telefone_contato = "99999-9999"

resultado = agenda(nome_contato, telefone_contato)
print(resultado)


