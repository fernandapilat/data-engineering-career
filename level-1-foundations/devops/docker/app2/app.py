from flask import Flask, request, redirect, render_template_string
import sqlite3
import os

app = Flask(__name__)

DB_PATH = os.environ.get("DB_PATH", "data/app.db")

HTML_TEMPLATE = """
<!doctype html>
<html lang="pt-br">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>App2 · SQLite + Docker</title>
  <style>
    :root {
      --bg: #f4f6fb;
      --card: #ffffff;
      --text: #1e293b;
      --muted: #64748b;
      --primary: #4f46e5;
      --primary-hover: #4338ca;
      --border: #e2e8f0;
      --danger-bg: #fef2f2;
      --danger-text: #dc2626;
      --badge-bg: #eef2ff;
      --badge-text: #4338ca;
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      padding: 40px 16px;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
    }

    .container {
      max-width: 560px;
      margin: 0 auto;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 28px;
      box-shadow: 0 10px 25px rgba(15, 23, 42, 0.06);
    }

    .header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 8px;
    }

    h1 {
      margin: 0;
      font-size: 1.5rem;
      letter-spacing: -0.02em;
    }

    .badge {
      background: var(--badge-bg);
      color: var(--badge-text);
      font-size: 0.8rem;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: 999px;
      white-space: nowrap;
    }

    .subtitle {
      margin: 0 0 22px;
      color: var(--muted);
      font-size: 0.92rem;
    }

    .add-form {
      display: flex;
      gap: 10px;
      margin-bottom: 24px;
    }

    .add-form input[type="text"] {
      flex: 1;
      padding: 11px 14px;
      border: 1px solid var(--border);
      border-radius: 10px;
      font-size: 0.95rem;
      outline: none;
      transition: border-color 0.15s, box-shadow 0.15s;
    }

    .add-form input[type="text"]:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.15);
    }

    button {
      border: none;
      border-radius: 10px;
      padding: 11px 16px;
      font-size: 0.92rem;
      font-weight: 600;
      cursor: pointer;
      transition: background-color 0.15s, transform 0.05s;
    }

    button:active {
      transform: scale(0.99);
    }

    .btn-primary {
      background: var(--primary);
      color: #fff;
    }

    .btn-primary:hover {
      background: var(--primary-hover);
    }

    .item-list {
      list-style: none;
      margin: 0;
      padding: 0;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .item-card {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 12px 14px;
      border: 1px solid var(--border);
      border-radius: 12px;
      background: #fafbff;
    }

    .item-info {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }

    .item-id {
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--muted);
      background: var(--border);
      padding: 2px 8px;
      border-radius: 6px;
    }

    .item-name {
      font-size: 0.95rem;
      word-break: break-word;
    }

    .btn-delete {
      background: transparent;
      color: var(--danger-text);
      padding: 6px 10px;
      font-size: 0.82rem;
    }

    .btn-delete:hover {
      background: var(--danger-bg);
    }

    .empty {
      text-align: center;
      color: var(--muted);
      padding: 24px 12px;
      border: 1px dashed var(--border);
      border-radius: 12px;
      font-size: 0.92rem;
    }
  </style>
</head>
<body>
  <main class="container">
    <div class="header">
      <h1>Itens salvos</h1>
      <span class="badge">{{ items|length }} {{ "item" if items|length == 1 else "itens" }}</span>
    </div>
    <p class="subtitle">Dados persistidos em SQLite via volume Docker</p>

    <form class="add-form" method="POST">
      <input type="text" name="name" placeholder="Digite um novo item..." required autofocus>
      <button class="btn-primary" type="submit">Adicionar</button>
    </form>

    {% if items %}
      <ul class="item-list">
        {% for item in items %}
          <li class="item-card">
            <div class="item-info">
              <span class="item-id">#{{ item[0] }}</span>
              <span class="item-name">{{ item[1] }}</span>
            </div>
            <form method="POST" action="/delete/{{ item[0] }}" style="margin: 0;">
              <button class="btn-delete" type="submit" title="Remover item">Excluir</button>
            </form>
          </li>
        {% endfor %}
      </ul>
    {% else %}
      <div class="empty">Nenhum item cadastrado ainda. Adicione o primeiro acima!</div>
    {% endif %}
  </main>
</body>
</html>
"""

def init_db():
    db_dir = os.path.dirname(DB_PATH)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT)")
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def index():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    if request.method == "POST":
        name = (request.form.get("name") or "").strip()
        if name:
            c.execute("INSERT INTO items (name) VALUES (?)", (name,))
            conn.commit()
        conn.close()
        return redirect("/")

    c.execute("SELECT id, name FROM items ORDER BY id DESC")
    items = c.fetchall()
    conn.close()
    return render_template_string(HTML_TEMPLATE, items=items)

@app.route("/delete/<int:item_id>", methods=["POST"])
def delete_item(item_id):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM items WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)