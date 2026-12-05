"""Exemplo local de consulta parametrizada, sem login ou dados reais."""
import sqlite3
from contextlib import closing

BUSCAR = "SELECT nome FROM clientes WHERE nome = ?"

def criar_demo(conexao: sqlite3.Connection) -> None:
    conexao.execute("CREATE TABLE clientes (nome TEXT PRIMARY KEY)")
    conexao.executemany(
        "INSERT INTO clientes (nome) VALUES (?)",
        [("Rafael Demo",), ("D'Ávila",)],
    )

def buscar_cliente(conexao: sqlite3.Connection, nome: str) -> str | None:
    linha = conexao.execute(BUSCAR, (nome,)).fetchone()
    return linha[0] if linha else None

def main() -> None:
    with closing(sqlite3.connect(":memory:")) as conexao:
        criar_demo(conexao)
        for nome in ("Rafael Demo", "Estela Demo", "D'Ávila"):
            resultado = buscar_cliente(conexao, nome)
            print(f"{nome}: {resultado or 'não encontrado'}")

if __name__ == "__main__":
    main()
