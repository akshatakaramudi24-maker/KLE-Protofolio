from database.connection import get_db_connection

class ContactMessage:
    @staticmethod
    def init_table():
        """Creates the contact_messages table in the SQLite database if it doesn't exist."""
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS contact_messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    subject TEXT NOT NULL,
                    message TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
        finally:
            conn.close()

    @staticmethod
    def create(name, email, subject, message):
        """Inserts a new contact message into the SQLite database."""
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO contact_messages (name, email, subject, message)
                VALUES (?, ?, ?, ?)
            ''', (name, email, subject, message))
            conn.commit()
            new_id = cursor.lastrowid
            return new_id
        finally:
            conn.close()

    @staticmethod
    def get_all():
        """Retrieves all contact messages sorted by most recent."""
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM contact_messages ORDER BY created_at DESC')
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()
