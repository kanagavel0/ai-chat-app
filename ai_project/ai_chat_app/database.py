import sqlite3
import hashlib

def init_db():
    conn = sqlite3.connect('chat.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS history (user TEXT, message TEXT, response TEXT)''')
    conn.commit()
    conn.close()

def create_user(username, password):
    conn = sqlite3.connect('chat.db')
    c = conn.cursor()
    c.execute("INSERT INTO users VALUES (?, ?)", (username, password))
    conn.commit()
    conn.close()

def authenticate_user(username, password):
    conn = sqlite3.connect('chat.db')
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    result = c.fetchone()
    conn.close()
    return result is not None

def save_message(user, message, response):
    conn = sqlite3.connect('chat.db')
    c = conn.cursor()
    c.execute("INSERT INTO history VALUES (?, ?, ?)", (user, message, response))
    conn.commit()
    conn.close()

def get_history(user):
    conn = sqlite3.connect('chat.db')
    c = conn.cursor()
    c.execute("SELECT message, response FROM history WHERE user=?", (user,))
    history = c.fetchall()
    conn.close()
    return history

init_db()
# Create default user
create_user('test', hashlib.sha256('test'.encode()).hexdigest())