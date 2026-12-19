"""
Exemplo didático de código VULNERÁVEL a SQL Injection (apenas para estudo AppSec).
NÃO use este padrão em produção.
"""

import sqlite3


def autenticar_inseguro(usuario: str, senha: str) -> bool:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', 'segredo123')")

    # FALHA: concatenação direta de string permite SQL Injection
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None


if __name__ == "__main__":
    print("Login normal:", autenticar_inseguro("admin", "segredo123"))
