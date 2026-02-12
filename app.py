import sqlite3
from flask import Flask, render_template, jsonify
app = Flask(__name__)

@app.route('/')
def w209():
    file='about9.jpg'
    return render_template('w209.html',file=file)

@app.route('/api')
def api():
    return jsonify({"x": 5})

@app.route('/players/count')
def players():
    conn = sqlite3.connect("players_20.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users;")  
    count = cursor.fetchone()[0]
    return jsonify({"count": count})


if __name__ == '__main__':
    app.run()
