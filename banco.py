import sqlite3

conexao = sqlite3.connect("almoxarifado.db")

cursor = conexao.cursor()

# Tabela produtos
cursor.execute("""

CREATE TABLE IF NOT EXISTS produtos(

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    categoria TEXT NOT NULL,
    unidade TEXT NOT NULL

)

""")

# Tabela entradas
cursor.execute("""

CREATE TABLE IF NOT EXISTS entradas(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    produto_id INTEGER NOT NULL,

    quantidade INTEGER NOT NULL,

    data TEXT NOT NULL,

    FOREIGN KEY(produto_id)
    REFERENCES produtos(id)

)

""")
#tabela de saídas
cursor.execute("""

CREATE TABLE IF NOT EXISTS saidas(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    produto_id INTEGER NOT NULL,

    quantidade INTEGER NOT NULL,

    data TEXT NOT NULL,

    destino TEXT,

    FOREIGN KEY(produto_id)
    REFERENCES produtos(id)

)

""")

# Salva todas as alterações
conexao.commit()

# Fecha somente no final
conexao.close()

print("Banco criado com sucesso!")