from flask import Flask, request, jsonify, render_template_string
import sqlite3

app = Flask(__name__)
DB = "laboratorio.db"

def conectar():
    return sqlite3.connect(DB)

def preparar_banco():
    with conectar() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL
            )
        """)
        total = db.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0]
        if total == 0:
            db.executemany(
                "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
                [
                    ("Ana", "ana@lab.local"),
                    ("Bruno", "bruno@lab.local"),
                    ("Carla", "carla@lab.local")
                ]
            )

@app.route("/")
def inicio():
    termo = request.args.get("nome", "")
    resultados = None

    if "nome" in request.args:
        with conectar() as db:
            resultados = db.execute(
                "SELECT nome, email FROM usuarios WHERE nome LIKE ?",
                (f"%{termo}%",)
            ).fetchall()

    return render_template_string("""
    <!doctype html>
    <html lang="pt-br">
    <meta charset="utf-8">
    <title>Laboratório de Segurança</title>
    <h1>Laboratório de SQL Injection</h1>
    <p>Busca segura de usuários — Flask + SQLite.</p>
    <form>
      <input name="nome" placeholder="Digite um nome">
      <button>Pesquisar</button>
    </form>
    {% if resultados is not none %}
      <h2>Resultados</h2>
      {% for u in resultados %}
        <p>{{ u[0] }} — {{ u[1] }}</p>
      {% else %}
        <p>Nenhum resultado.</p>
      {% endfor %}
    {% endif %}
    """, termo=termo, resultados=resultados)

@app.route("/sqli")
def sqli():
    termo = request.args.get("nome", "")
    # VULNERABILIDADE INTENCIONAL: concatenação direta de entrada SQL.
    consulta = f"SELECT nome, email FROM usuarios WHERE nome LIKE '%{termo}%'"
    with conectar() as db:
        resultados = db.execute(consulta).fetchall()
    return jsonify(resultados)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    preparar_banco()
    app.run(host="127.0.0.1", port=5000)
