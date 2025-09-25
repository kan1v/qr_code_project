import os
import psycopg2
from psycopg2.extras import DictCursor
from dotenv import load_dotenv

load_dotenv()

dbname = os.getenv("DB_NAME")
dbuser = os.getenv("DB_USER")
dbpassword = os.getenv("DB_PASSWORD")
dbhost = os.getenv("DB_HOST", "localhost")

conn = psycopg2.connect(
    dbname=dbname,
    user=dbuser,
    password=dbpassword,
    host=dbhost,
    cursor_factory=DictCursor
)
conn.autocommit = True


class FDataBase:
    def __init__(self, conn):
        self.conn = conn
        self.cur = conn.cursor()

    # регистрация пользователя
    def add_user(self, tg_id, full_name, phone):
        self.cur.execute("""
            INSERT INTO users (tg_id, full_name, phone)
            VALUES (%s, %s, %s)
            ON CONFLICT (tg_id) DO NOTHING
            RETURNING id;
        """, (tg_id, full_name, phone))
        row = self.cur.fetchone()
        return row["id"] if row else None

    # получить данные пользователя
    def get_user(self, tg_id):
        self.cur.execute("SELECT * FROM users WHERE tg_id=%s", (tg_id,))
        return self.cur.fetchone()

    # изменить роль пользователя
    def set_role(self, tg_id, role):
        self.cur.execute("UPDATE users SET role=%s WHERE tg_id=%s", (role, tg_id))

    # добавить QR-код (с проверкой лимита)
    def add_qrcode(self, tg_id, qr_data):
        user = self.get_user(tg_id)
        if not user:
            return False, "Пользователь не найден"

        limits = {"basic": 1, "subscriber": 2, "premium": 10}
        role = user["role"]
        max_codes = limits.get(role, 1)

        self.cur.execute("SELECT COUNT(*) FROM qrcodes WHERE user_id=%s", (user["id"],))
        count = self.cur.fetchone()[0]

        if count >= max_codes:
            return False, f"Достигнут лимит ({max_codes}) QR-кодов"

        self.cur.execute("INSERT INTO qrcodes (user_id, qr_data) VALUES (%s, %s)",
                         (user["id"], qr_data))
        return True, "QR-код добавлен"

    # получить все QR-коды пользователя
    def get_qrcodes(self, tg_id):
        user = self.get_user(tg_id)
        if not user:
            return []
        self.cur.execute("SELECT * FROM qrcodes WHERE user_id=%s", (user["id"],))
        return self.cur.fetchall()
