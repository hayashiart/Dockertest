from flask import Flask
import pymysql

app = Flask(__name__)

connection = pymysql.connect(
    host="mysql-db",
    user="root",
    password="rootpassword",
    database="clienthub",
    cursorclass=pymysql.cursors.DictCursor
)

# Création table + insertion des 3 clients (exécuté au démarrage)
with connection.cursor() as cursor:
    cursor.execute("CREATE TABLE IF NOT EXISTS clients (id INT AUTO_INCREMENT PRIMARY KEY, nom VARCHAR(100))")
    cursor.execute("INSERT INTO clients (nom) VALUES ('client1'), ('client2'), ('client3')")  # ← CORRIGÉ ICI !
connection.commit()

@app.route('/')
def hello():
    return "Bienvenue sur l'API ClientHub ! <a href='/clients'>Voir les clients</a>"

@app.route('/clients')
def clients():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM clients")
        result = cursor.fetchall()
        
        html = "<h3>Liste des clients :</h3><ul>"
        for row in result:
            html += f"<li>{row['id']} → {row['nom']}</li>"
        html += "</ul>"
        return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)