from flask import Flask, render_template, request, redirect
import sqlite3
#sempre que precisarmos nos conectar ao db essa função vai ser chamada
def conectar():

    conexao = sqlite3.connect("almoxarifado.db")

    conexao.row_factory = sqlite3.Row

    return conexao

# Cria a aplicação Flask
app = Flask(__name__)


# Página inicial
@app.route("/produtos", methods=["GET", "POST"])
def produtos():

    

    conexao = conectar()
    cursor = conexao.cursor()

    # Quando clicar em Salvar
    if request.method == "POST":

        nome = request.form["nome"]
        categoria = request.form["categoria"]
        unidade = request.form["unidade"]

        cursor.execute("""

        INSERT INTO produtos

        (nome, categoria, unidade)

        VALUES (?, ?, ?)

        """,(nome, categoria, unidade))

        conexao.commit()

        return redirect("/produtos")

    # Busca todos os produtos
    cursor.execute("SELECT * FROM produtos")

    produtos = cursor.fetchall()

    conexao.close()

    return render_template("produtos.html", produtos=produtos)

#edita os produtos, usando Get para receber os dados da tabela e editar e Post para enviar e atualizar a tabela
@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    conexao = conectar()
    cursor = conexao.cursor()

    if request.method == "POST":

        nome = request.form["nome"]
        categoria = request.form["categoria"]
        unidade = request.form["unidade"]

        cursor.execute("""

        UPDATE produtos

        SET

        nome=?,

        categoria=?,

        unidade=?

        WHERE id=?

        """, (nome, categoria, unidade, id))

        conexao.commit()

        conexao.close()

        return redirect("/produtos")
#busca somente o id do produto selecionado
    cursor.execute("SELECT * FROM produtos WHERE id=?", (id,))

    produto = cursor.fetchone()

    conexao.close()

    return render_template("editar.html", produto=produto)
#para excluir algum cadastro
@app.route("/excluir/<int:id>")
def excluir(id):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM produtos WHERE id=?",
        (id,)
    )

    conexao.commit()
    conexao.close()

    return redirect("/produtos")


@app.route("/entradas", methods=["GET", "POST"])
def entradas():

    conexao = conectar()
    cursor = conexao.cursor()

    # Buscar todos os produtos
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    if request.method == "POST":

        produto_id = request.form["produto"]
        quantidade = request.form["quantidade"]
        data = request.form["data"]

        cursor.execute("""

        INSERT INTO entradas

        (produto_id, quantidade, data)

        VALUES (?, ?, ?)

        """, (produto_id, quantidade, data))

        conexao.commit()

        return redirect("/entradas")

    cursor.execute("""

    SELECT
        entradas.id,
        produtos.nome,
        entradas.quantidade,
        entradas.data

    FROM entradas

    INNER JOIN produtos

    ON entradas.produto_id = produtos.id

    ORDER BY entradas.id DESC

    """)

    entradas = cursor.fetchall()

    conexao.close()

    return render_template(
        "entradas.html",
        produtos=produtos,
        entradas=entradas
    )

#rota das saídas 
@app.route("/saidas", methods=["GET", "POST"])
def saidas():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    if request.method == "POST":

        produto_id = request.form["produto"]
        quantidade = int(request.form["quantidade"])
        data = request.form["data"]
        destino = request.form["destino"]

        # Total de entradas
        cursor.execute("""

        SELECT COALESCE(SUM(quantidade),0)

        FROM entradas

        WHERE produto_id = ?

        """, (produto_id,))

        total_entradas = cursor.fetchone()[0]

        # Total de saídas
        cursor.execute("""

        SELECT COALESCE(SUM(quantidade),0)

        FROM saidas

        WHERE produto_id = ?

        """, (produto_id,))

        total_saidas = cursor.fetchone()[0]

        estoque_atual = total_entradas - total_saidas

        # Validação
        if quantidade > estoque_atual:

            conexao.close()

            return f"""
            <h2>❌ Estoque insuficiente</h2>
            <p>Disponível: {estoque_atual}</p>
            <a href='/saidas'>Voltar</a>
            """

        # Salvar saída
        cursor.execute("""

        INSERT INTO saidas

        (produto_id, quantidade, data, destino)

        VALUES (?, ?, ?, ?)

        """, (

            produto_id,
            quantidade,
            data,
            destino

        ))

        conexao.commit()

        return redirect("/saidas")

    # Mostrar histórico
    cursor.execute("""

    SELECT
        saidas.id,
        produtos.nome,
        saidas.quantidade,
        saidas.data,
        saidas.destino

    FROM saidas

    INNER JOIN produtos
    ON produtos.id = saidas.produto_id

    ORDER BY saidas.id DESC

    """)

    saidas = cursor.fetchall()

    conexao.close()

    return render_template(
        "saidas.html",
        produtos=produtos,
        saidas=saidas
    )
    
#rota do estoque
@app.route("/estoque")
def estoque():

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""

    SELECT

     p.id,
     p.nome,
     p.categoria,
     p.unidade,

     COALESCE(

         (
            SELECT SUM(e.quantidade)

            FROM entradas e

            WHERE e.produto_id = p.id

         ),0

     ) AS entradas,

     COALESCE(

         (
             SELECT SUM(s.quantidade)

             FROM saidas s

             WHERE s.produto_id = p.id

         ),0

     ) AS saidas

 FROM produtos p
 
 ORDER BY p.nome

 """)
    estoque = cursor.fetchall()

    conexao.close()

    return render_template(
        "estoque.html",
        estoque=estoque
    )

# Página inicial
@app.route("/")
def inicio():
    return render_template("index.html")


# Inicia o servidor
if __name__ == "__main__":
    app.run(debug=True)