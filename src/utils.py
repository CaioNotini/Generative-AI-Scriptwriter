import re

def limpar_nome(nome):
    nome_limpo = re.sub(r'[<>:"/\\|?*]', '', nome)
    nome_limpo = nome_limpo.strip()
    return nome_limpo
