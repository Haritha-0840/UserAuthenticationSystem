from flask import Flask, render_template, request, redirect, session, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

app = Flask(__name__)
app.secret_key = "maincrafts_secret_key"

# Create database table
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

init_db()
@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/register_user', methods=['POST'])
def register_user():

    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    password = generate_password_hash(request.form['password'])

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users(name,email,phone,password) VALUES(?,?,?,?)",
            (name, email, phone, password)
        )

        conn.commit()

    except sqlite3.IntegrityError:

        return "Email already exists!"

    finally:
        conn.close()

    return redirect('/login')

@app.route('/')
def home():
    if 'user' in session:
        return redirect('/dashboard')
    return redirect('/login')
    



@app.route('/delete/<int:id>')
def delete_user(id):
    if 'user' not in session:
        return redirect('/login')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM users WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/dashboard')

@app.route('/update/<int:id>', methods=['POST'])
def update_user(id):
    if 'user' not in session:
        return redirect('/login')

    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE users
        SET name=?, email=?, phone=?
        WHERE id=?
    """, (name, email, phone, id))

    conn.commit()
    conn.close()

    return redirect('/dashboard')

@app.route('/edit/<int:id>')
def edit_user(id):
    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id=?", (id,))
    user = cursor.fetchone()

    conn.close()

    return render_template('edit.html', user=user)

@app.route('/login')
def login():
    if 'user' in session:
        return redirect('/dashboard')
    return render_template('login.html')

@app.route('/login_user', methods=['POST'])
def login_user():

    email = request.form['email']
    password = request.form['password']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    if user and check_password_hash(user[4], password):

        session['user'] = user[1]

        return redirect('/dashboard')

    return "Invalid Email or Password"

@app.route('/dashboard')
def dashboard():

    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()

    return render_template(
        'dashboard.html',
        users=users,
        username=session['user']
    )

@app.route('/logout')
def logout():

    session.pop('user', None)

    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)