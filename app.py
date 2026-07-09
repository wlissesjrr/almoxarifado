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


@app.route("/entradas")
def entradas():

    return render_template("entradas.html")

# Página inicial
@app.route("/")
def inicio():
    return render_template("index.html")


# Inicia o servidor
if __name__ == "__main__":
    app.run(debug=True)