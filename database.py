import sqlite3


def create_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    #criando a tabela caso ela não exista
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL
                 )''')

    conn.commit()
    conn.close()

def insert_user(username,password):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    if password and username:
        c.execute('''INSERT INTO users (username, password)VALUES (?,?)''', (username,password))
        conn.commit()
        conn.close()

        return "success"

    return "error"

def get_user(username):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute('''SELECT * FROM users WHERE username = ?''', (username,))
    user = c.fetchone()
    conn.close()

    return user