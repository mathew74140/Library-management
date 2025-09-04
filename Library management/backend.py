import sqlite3

class LibraryDB:
    def __init__(self, db_path='library.db'):
        self.conn = sqlite3.connect(db_path)
        self.cur = self.conn.cursor()
        self.cur.execute('''
            CREATE TABLE IF NOT EXISTS Library (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                author TEXT,
                year TEXT,
                ISBN TEXT
            )
        ''')
        self.conn.commit()

    def insert(self, title, author, year, ISBN):
        self.cur.execute('INSERT INTO Library (title, author, year, ISBN) VALUES (?, ?, ?, ?)',
                         (title, author, year, ISBN))
        self.conn.commit()

    def select(self):
        self.cur.execute('SELECT * FROM Library')
        return self.cur.fetchall()

    def search(self, title="", author="", year="", ISBN=""):
        self.cur.execute('''
            SELECT * FROM Library WHERE
            title LIKE ? AND
            author LIKE ? AND
            year LIKE ? AND
            ISBN LIKE ?
        ''', (f'%{title}%', f'%{author}%', f'%{year}%', f'%{ISBN}%'))
        return self.cur.fetchall()

    def delete(self, id):
        self.cur.execute('DELETE FROM Library WHERE id = ?', (id,))
        self.conn.commit()

    def update(self, id, title, author, year, ISBN):
        self.cur.execute('''
            UPDATE Library SET title = ?, author = ?, year = ?, ISBN = ? WHERE id = ?
        ''', (title, author, year, ISBN, id))
        self.conn.commit()

    def __del__(self):
        self.conn.close()