def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    texto = texto.strip()

    if not texto:
        return None, "O campo de pessoas não pode ficar vazio"

    try:
        tamanho = int(texto)
    except (TypeError, ValueError):
        return None, "Digite um número inteiro válido"

    if tamanho < 1 or tamanho > 8:
        return None, "O grupo deve ter entre 1 a 8 pessoas"

    return tamanho, None


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    resultado = []

    for oficina in oficinas:
        if oficina["aberta"] and oficina["vagas"] >= tamanho:
            resultado.append(oficina)

    return resultado

# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
# Uma oficina só entra no resultado quando está aberta e tem vagas suficientes.
#
# Robótica e Cinema para um grupo de 4 pessoas:
# Robótica está aberta e possui exatamente 4 vagas, então é incluída.
# Cinema está fechada, apesar de possuir 8 vagas, portanto não é incluída.
#
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
# A condição seria oficina["vagas"] >= tamanho + 1.
# Com 4 pessoas, Robótica ficaria fora (4 vagas, nenhuma vaga sobraria)
# e Fotografia seria incluída (6 vagas, deixando 2 vagas sobrando).
