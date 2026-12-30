# Site da Biblioteca do Bairro, fictícia. Uso exclusivo em laboratório.
import os
import sqlite3
import time
from urllib.parse import quote

from flask import Flask, g, redirect, render_template, request, session

app = Flask(__name__, template_folder="templates")
app.secret_key = os.urandom(32)
app.config["SESSION_COOKIE_NAME"] = os.environ["NOME_COOKIE"]
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

ARQUIVO_BANCO = "/tmp/biblioteca.db"


def abrir_banco():
    banco = sqlite3.connect(ARQUIVO_BANCO)
    banco.row_factory = sqlite3.Row
    return banco


def criar_banco():
    if os.path.exists(ARQUIVO_BANCO):
        os.remove(ARQUIVO_BANCO)
    banco = abrir_banco()
    # Senha guardada sem proteção de propósito, para a consulta ficar simples de ler.
    banco.execute("CREATE TABLE equipe (id INTEGER, usuario TEXT, nome TEXT, cargo TEXT, senha TEXT)")
    banco.execute("CREATE TABLE multas (leitor TEXT, valor TEXT)")
    banco.executemany("INSERT INTO equipe VALUES (?, ?, ?, ?, ?)", [
        (1, "joao", "João Exemplo", "atendente", os.environ["SENHA_JOAO"]),
        (2, "marta", "Marta Exemplo", "administradora", os.environ["SENHA_MARTA"]),
    ])
    banco.executemany("INSERT INTO multas VALUES (?, ?)", [
        ("Leitor Fictício 1", "R$ 4,00"),
        ("Leitor Fictício 2", "R$ 12,50"),
    ])
    banco.commit()
    banco.close()


@app.route("/")
def inicio():
    if "equipe_id" not in session:
        return render_template("login.html", erro=None)
    banco = abrir_banco()
    multas = banco.execute("SELECT * FROM multas").fetchall()
    banco.close()
    return render_template("painel.html", nome=session["nome"], cargo=session["cargo"], multas=multas)


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario", "")
    senha = request.form.get("senha", "")
    g.tentou = usuario
    banco = abrir_banco()
    try:
        consulta = "SELECT * FROM equipe WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
        pessoa = banco.execute(consulta).fetchone()
    except sqlite3.Error:
        return render_template("login.html", erro="Erro interno no banco de dados."), 500
    finally:
        banco.close()
    if pessoa is None:
        return render_template("login.html", erro="Usuário ou senha incorretos."), 401
    session["equipe_id"] = pessoa["id"]
    session["nome"] = pessoa["nome"]
    session["cargo"] = pessoa["cargo"]
    return redirect("/")


@app.route("/sair", methods=["POST"])
def sair():
    session.clear()
    return redirect("/")


@app.after_request
def registrar(resposta):
    # A senha nunca vai para o log. quote() troca sinais por códigos: a aspa vira %27.
    hora = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    tentou = quote(g.get("tentou", "-")[:80]) or "-"
    print(f"{hora} ip={request.remote_addr} usuario={tentou} "
          f"{request.method} {quote(request.path)} {resposta.status_code}", flush=True)
    return resposta


if __name__ == "__main__":
    criar_banco()
    app.run(host="0.0.0.0", port=5000, debug=False)
