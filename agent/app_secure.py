# Versão didática com valores separados da instrução SQL.
# O placeholder '?' deve corresponder ao driver de banco utilizado.

def construir_consulta(usuario, senha):
    consulta = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    parametros = (usuario, senha)
    return consulta, parametros
