import sqlite3


def fazer_login(usuario, senha):
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        cursor = conexao.cursor()
        query = (
            "SELECT 1 FROM usuarios "
            "WHERE username = :usuario AND password = :senha"
        )
        cursor.execute(query, {"usuario": usuario, "senha": senha})
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."
