import sqlite3
from contextlib import closing

DB_PATH = "banco_de_dados.db"


def fazer_login(usuario: str, senha: str) -> str:
    with closing(sqlite3.connect(DB_PATH)) as conexao:
        resultado = conexao.execute(
            """
            SELECT 1
            FROM usuarios
            WHERE username = ? AND password = ?
            LIMIT 1
            """,
            (usuario, senha),
        ).fetchone()

    return "ACESSO PERMITIDO" if resultado else "ACESSO NEGADO"
