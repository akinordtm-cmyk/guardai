# Exemplo didático para análise estática de segurança.
# Não utilizar em produção.

def construir_consulta(usuario, senha):
    return f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
