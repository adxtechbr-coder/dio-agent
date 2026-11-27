from flask import Flask, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    c.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('admin', 'senha123')")
    c.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('user', 'abc456')")
    conn.commit()
    conn.close()

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    # VULNERÁVEL: Concatenação direta de string (SQL Injection)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    c.execute(query)

    user = c.fetchone()
    conn.close()

    if user:
        return f"Login bem-sucedido! Bem-vindo, {user[1]}"
    return "Credenciais inválidas", 401

if __name__ == "__main__":
    init_db()
    app.run(debug=True)