from database import conectar

def inserir_transacao(descricao, valor, tipo, data):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO transacoes (descricao, valor, tipo, data)
    VALUES (?, ?, ?, ?)
    """, (descricao, valor, tipo, data))

    conn.commit()
    conn.close()


def listar_transacoes():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transacoes")
    dados = cursor.fetchall()

    conn.close()
    return dados


def deletar_transacao(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM transacoes WHERE id = ?", (id,))
    
    conn.commit()
    conn.close()