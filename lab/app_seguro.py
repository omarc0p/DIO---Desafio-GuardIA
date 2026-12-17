"""Laboratório do GuardIA — AppSec.

Mesmo login de lab/app.py, já corrigido: a consulta é parametrizada, então o
que a pessoa digita sempre volta para o SQLite como DADO, nunca como SQL.
Use este arquivo para validar que a mitigação funcionou (depois da varredura).

Uso:
    python3 lab/app_seguro.py
"""

import sqlite3

BANCO = "lab/laboratorio.db"

USUARIOS_SEED = [
    (1, "admin", "senha-admin-123"),
    (2, "dev01", "senha-dev01"),
    (3, "dev02", "senha-dev02"),
]


def conectar():
    return sqlite3.connect(BANCO)


def preparar_banco():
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
    """Versão CORRIGIDA: placeholders `?` + tupla de valores.

    A query é fixa. O valor digitado nunca muda o significado do SQL.
    """
    query = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    with conectar() as con:
        return con.execute(query, (usuario, senha)).fetchone()


def listarUsuarios():
    """Outro caso clássico: aqui o placeholder NÃO serve (tabela não é valor),
    então a whitelist é o que protege."""
    query = "SELECT usuario FROM usuarios ORDER BY {} LIMIT 10".format("usuario")
    with conectar() as con:
        return [linha[0] for linha in con.execute(query)]


CASOS = [
    ("dev01", "senha-dev01", True, "login válido"),
    ("dev01", "senha-errada", False, "login inválido"),
    ("' OR 1=1 -- ", "qualquer", False, "injeção: agora vira dado, não autentica"),
    ("admin' -- ", "qualquer", False, "injeção: o comentário também é dado"),
    ("' UNION SELECT id, senha FROM usuarios-- ", "qualquer", False, "injeção: nada de UNION"),
]


def rotular(texto):
    texto = repr(texto)
    return texto if len(texto) <= 40 else texto[:37] + "..."


def main():
    preparar_banco()
    print(f"{'USUÁRIO':<41} {'SENHA':<13} RESULTADO")
    print("-" * 96)
    falhas = 0
    for usuario, senha, esperado, descricao in CASOS:
        resultado = autenticar(usuario, senha)
        obtido = resultado is not None
        ok = "OK " if obtido == esperado else "FALHOU"
        falhas += obtido != esperado
        situacao = f"logado como {resultado[1]} (id {resultado[0]})" if resultado else "negado"
        print(f"{rotular(usuario):<41} {rotular(senha):<13} {situacao:<30} {ok} [{descricao}]")
    print("-" * 96)
    print(f"Usuários visíveis: {', '.join(listarUsuarios())}")
    print("Todos os casos se comportaram como esperado." if not falhas else f"{falhas} caso(s) fora do esperado.")


if __name__ == "__main__":
    main()