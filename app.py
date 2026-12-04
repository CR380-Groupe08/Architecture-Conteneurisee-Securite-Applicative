import os
import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

def get_db_connection():
    password = os.environ.get("POSTGRES_PASSWORD", "")
    if password in {"", "ChangerCeMotDePasse2026!", "SuperSecretPass2026!"}:
        raise RuntimeError(
            "Sécurité (CWE-1392) : remplacez le mot de passe par défaut dans .env avant d'utiliser la base de données."
        )
    conn = psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        database=os.environ.get("POSTGRES_DB", "app_db"),
        user=os.environ.get("POSTGRES_USER", "app_user"),
        password=password
    )
    return conn
    )

def init_db():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""            CREATE TABLE IF NOT EXISTS notes (                id SERIAL PRIMARY KEY,                contenu TEXT NOT NULL            );        """)
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Erreur d'initialisation DB: {e}")


@app.route('/')
def index():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM notes;")
        row = cur.fetchone()
        count = row[0] if row else 0  
        cur.close()
        conn.close()
        return jsonify({
            "status": "ok",
            "database": "connectée",
            "total_notes": count
        }), 200
    except Exception as e:
        return jsonify({"status": "erreur", "message": str(e)}), 500

@app.route('/notes', methods=['GET', 'POST'])
def handle_notes():
    conn = get_db_connection()
    cur = conn.cursor()
    if request.method == 'POST':
        data = request.get_json() or {}
        contenu = data.get('contenu', 'Note de test CR380')
        cur.execute("INSERT INTO notes (contenu) VALUES (%s) RETURNING id;", (contenu,))
        new_id = cur.fetchone()[0]  
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({"status": "ajouté", "id": new_id, "contenu": contenu}), 201
    else:
        cur.execute("SELECT id, contenu FROM notes;")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify([{"id": id_, "contenu": contenu} for id_, contenu in rows]), 200

# À la place de :
# if __name__ == '__main__':
#     init_db()
#     app.run(host='0.0.0.0', port=5000)

# Utiliser ceci à la fin du fichier :
init_db()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
