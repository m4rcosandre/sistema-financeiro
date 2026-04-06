import sqlite3

def conectar():
    return sqlite3.connect("financeiro.db")


def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descricao TEXT,
        valor REAL,
        tipo TEXT,
        data TEXT
    )
    """)

    conn.commit()
    conn.close()