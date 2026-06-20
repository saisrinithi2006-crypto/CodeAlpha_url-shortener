from flask import Flask, render_template, request, redirect
import sqlite3
import random
import string

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():

    if request.method == 'POST':

        long_url = request.form['url']

        short_code = ''.join(
            random.choices(
                string.ascii_letters + string.digits,
                k=6
            )
        )

        conn = sqlite3.connect('database.db')

        conn.execute(
            "INSERT INTO urls(long_url, short_code) VALUES (?, ?)",
            (long_url, short_code)
        )

        conn.commit()
        conn.close()

        return f"Short URL: http://127.0.0.1:5000/{short_code}"

    return render_template('index.html')


@app.route('/<short_code>')
def redirect_url(short_code):

    conn = sqlite3.connect('database.db')

    cursor = conn.execute(
        "SELECT long_url FROM urls WHERE short_code=?",
        (short_code,)
    )

    row = cursor.fetchone()

    conn.close()

    if row:
        return redirect("https://" + row[0])

    return "URL Not Found"


if __name__ == '__main__':
    app.run(debug=True)