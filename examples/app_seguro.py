"""
Exemplo didático CORRIGIDO contra SQL Injection usando consulta parametrizada.
"""

import sqlite3


def autenticar_seguro(usuario: str, senha: str) -> bool:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', 'segredo123')")

    # CORREÇÃO: placeholders (?) separam código SQL dos dados do usuário
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None


if __name__ == "__main__":
    print("Login normal:", autenticar_seguro("admin", "segredo123"))
    print("Tentativa inválida:", autenticar_seguro("admin' OR '1'='1", "qualquer"))
