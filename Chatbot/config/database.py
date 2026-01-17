import psycopg2
from psycopg2 import Error

class Database:
    def __init__(self):
        self.host = "127.0.0.1"
        self.database = "chatbot" # Verifica que tu DB se llame así y no 'chifa_db'
        self.user = "postgres"
        self.password = "retroman80"
        self.port = "5432"
        self.conn = None
        self.cursor = None

    def connect(self):
        """Establece la conexión a la base de datos"""
        try:
            self.conn = psycopg2.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                port=self.port
            )
            self.cursor = self.conn.cursor()
            print(f"Conexión exitosa a la base de datos: {self.database}")
        except Error as error:
            print(f"Error al conectar a PostgreSQL: {error}")

    def get_connection(self):
        """Retorna la conexión. Si no existe, la crea."""
        if not self.conn or self.conn.closed:
            self.connect()
        return self.conn

    def disconnect(self):
        """Cierra la conexión correctamente"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
            print("Conexión a PostgreSQL cerrada.")

# Instancia para usar en app.py
db = Database()
