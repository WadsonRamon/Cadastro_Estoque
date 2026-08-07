import sqlite3

def conectar():
    return sqlite3.connect("produtos.db")

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS produtos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    preco REAL NOT NULL,
                    quantidade INTEGER NOT NULL)
                    """)

    conn.commit()
    conn.close()

# cadastrar
def inserir_produto(nome, preco, quantidade):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
                    INSERT INTO produtos (nome, preco, quantidade) 
                    VALUES (?, ?, ?)""", (nome, preco, quantidade)
                )
    conn.commit()
    conn.close()

# listar
def listar_produto():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    conn.close()
    return produtos

# buscar
def buscar_produtos(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos WHERE id = ?",(id,))
    produto = cursor.fetchone()

    conn.close()
    return produto

# remover
def remover_produto(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produtos WHERE id = ?", (id,))

    conn.commit()
    conn.close()

