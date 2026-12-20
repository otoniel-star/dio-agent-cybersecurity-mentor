import os
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from . import app


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "banco_de_dados.db"
        with closing(sqlite3.connect(self.db_path)) as conexao:
            conexao.execute(
                "CREATE TABLE usuarios (username TEXT NOT NULL, password TEXT NOT NULL)"
            )
            conexao.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("ana", "senha-correta"),
            )
            conexao.commit()
        self.old_cwd = Path.cwd()
        os.chdir(self.temp_dir.name)

    def tearDown(self):
        os.chdir(self.old_cwd)
        self.temp_dir.cleanup()

    def test_credenciais_validas_permitem_acesso(self):
        self.assertEqual(app.fazer_login("ana", "senha-correta"), "ACESSO PERMITIDO")

    def test_senha_incorreta_nega_acesso(self):
        self.assertEqual(app.fazer_login("ana", "senha-incorreta"), "ACESSO NEGADO")

    def test_entrada_com_sintaxe_sql_e_tratada_como_dado(self):
        usuario = "nao-existe' OR 1=1 -- "
        self.assertEqual(app.fazer_login(usuario, "qualquer"), "ACESSO NEGADO")


if __name__ == "__main__":
    unittest.main()
