import sqlite3

# Cria ou abre o banco
conexao = sqlite3.connect("almoxarifado.db")

cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    nome TEXT NOT NULL,

    categoria TEXT NOT NULL,

    unidade TEXT NOT NULL,

    estoque_minimo INTEGER,

    localizacao TEXT

)
""")

conexao.commit()
conexao.close()

print("Banco criado com sucesso!")

#cria as entradas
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