from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

@app.route('/') #route de base
def hello():
    return "Bienvenue sur l'API ClientHub !"

#@app.route('/health')
#def health():
#    return "OK"

@app.route('/clients') #connexion mysql 
def clients():
    try:
        conn = mysql.connector.connect(
            host='mysql-db',
            user='root',
            password='rootpassword',
            database='clienthub'
        )
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM clients")
        count = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return f"Nombre de clients en base : {count}"
    except Exception as e:
        return f"Erreur DB : {str(e)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)