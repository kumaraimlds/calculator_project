from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect('calculator.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS history
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  expression TEXT,
                  result TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ""
    if request.method == "POST":
        expression = request.form['expression']
        try:
            result = str(eval(expression))

            # Save to database
            conn = sqlite3.connect('calculator.db')
            c = conn.cursor()
            c.execute("INSERT INTO history (expression, result) VALUES (?, ?)",
                      (expression, result))
            conn.commit()
            conn.close()

        except:
            result = "Error"

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)

    

from flask import send_from_directory
import os

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(
        os.path.join(app.root_path, 'static'),
        'favicon.ico',
        mimetype='image/vnd.microsoft.icon'
    )

