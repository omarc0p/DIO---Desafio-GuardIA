"""Laboratório do GuardIA — AppSec.

Login de propósito vulnerável: a query SQL é montada concatenando o que a
pessoa digitou. Este arquivo é o "antes" da análise de vulnerabilidade.

Uso:
    python3 lab/app.py               # cria o banco e roda os casos de teste
    python3 lab/app.py "admin" x     # faz um login avulso
"""

import sqlite3
import sys

BANCO = "lab/laboratorio.db"

USUARIOS_SEED = [
    (1, "admin", "senha-admin-123"),
    (2, "dev01", "senha-dev01"),
    (3, "dev02", "senha-dev02"),
]


def conectar():
    return sqlite3.connect(BANCO)


def preparar_banco():
    """Cria a tabela e insere os usuários do laboratório (dados fictícios)."""
    with conectar() as con:
        con.execute(
            """
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY,
                usuario TEXT NOT NULL UNIQUE,
                senha TEXT NOT NULL
            )
            """
        )
        con.executemany(
            "INSERT OR IGNORE INTO usuarios (id, usuario, senha) VALUES (?, ?, ?)",
            USUARIOS_SEED,
        )


def autenticar(usuario, senha):
    """Versão VULNERÁVEL: a entrada é colada dentro do SQL.

    Quem digita não entrega um dado: entrega código SQL.
    """
    query = "SELECT id, usuario FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    with conectar() as con:
        return con.execute(query).fetchone()


CASOS = [
    ("dev01", "senha-dev01", "login válido"),
    ("dev01", "senha-errada", "login inválido"),
    ("' OR 1=1 -- ", "qualquer", "injeção: loga sem senha"),
    ("admin' -- ", "qualquer", "injeção: comenta o resto da query"),
    ("' UNION SELECT id, senha FROM usuarios-- ", "qualquer", "injeção: vaza a coluna senha"),
]


def rotular(texto):
    texto = repr(texto)
    return texto if len(texto) <= 40 else texto[:37] + "..."


def main():
    preparar_banco()
    print(f"{'USUÁRIO':<41} {'SENHA':<13} RESULTADO")
    print("-" * 96)
    for usuario, senha, descricao in CASOS:
        resultado = autenticar(usuario, senha)
        situacao = f"logado como {resultado[1]} (id {resultado[0]})" if resultado else "negado"
        print(f"{rotular(usuario):<41} {rotular(senha):<13} {situacao:<30} [{descricao}]")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        preparar_banco()
        print(autenticar(sys.argv[1], sys.argv[2]))
    else:
        main()