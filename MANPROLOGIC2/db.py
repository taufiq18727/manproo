import mysql.connector
from mysql.connector import Error
import streamlit as st


def get_connection():
    """
    Membuat koneksi ke MySQL menggunakan konfigurasi di st.secrets["mysql"].
    Contoh di .streamlit/secrets.toml:

    [mysql]
    host = "localhost"
    port = 3306
    database = "shopee_dashboard"
    user = "root"
    password = "password_anda"
    """
    cfg = st.secrets["mysql"]
    return mysql.connector.connect(
        host=cfg["host"],
        port=cfg.get("port", 3306),
        database=cfg["database"],
        user=cfg["user"],
        password=cfg["password"],
    )


def get_user(username: str, password: str):
    """
    Mengambil data user berdasarkan username & password.
    Password di sini masih plain text (sesuai kebutuhan demo).
    Untuk production, sebaiknya gunakan password hash (bcrypt/argon2).
    """
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT id, username, shop_id
            FROM users
            WHERE username = %s AND password = %s
            LIMIT 1
        """
        cursor.execute(query, (username, password))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return row
    except Error as e:
        # Untuk debugging di UI Streamlit
        st.error(f"Database error (get_user): {e}")
        return None


def save_scraping_session(user_id: int, shop_id: int, limit_value: int, status: str):
    """
    Menyimpan informasi sesi scraping.
    Mengembalikan scraping_session_id yang baru dibuat.
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO scraping_sessions (user_id, shop_id, limit_value, status)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (user_id, shop_id, limit_value, status))
        conn.commit()
        scraping_session_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return scraping_session_id
    except Error as e:
        st.error(f"Database error (save_scraping_session): {e}")
        return None


def save_reviews(scraping_session_id: int, shop_id: int, df):
    """
    Menyimpan hasil scraping + analisis (kalau sudah ada kolom Sentimen/Topik) ke tabel reviews.
    DataFrame diharapkan punya kolom:
      - Username, Rating, Tanggal, Produk, Review
      - optional: Sentimen, Confidence, Topik
    """
    if df is None or df.empty:
        return

    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO reviews (
                scraping_session_id,
                shop_id,
                username,
                rating,
                tanggal,
                produk,
                review_text,
                sentiment,
                confidence_score,
                topic
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        rows = []
        for _, row in df.iterrows():
            rows.append(
                (
                    scraping_session_id,
                    shop_id,
                    row.get("Username"),
                    row.get("Rating"),
                    row.get("Tanggal"),
                    row.get("Produk"),
                    row.get("Review"),
                    row.get("Sentimen") if "Sentimen" in df.columns else None,
                    row.get("Confidence") if "Confidence" in df.columns else None,
                    row.get("Topik") if "Topik" in df.columns else None,
                )
            )

        cursor.executemany(query, rows)
        conn.commit()
        cursor.close()
        conn.close()
    except Error as e:
        st.error(f"Database error (save_reviews): {e}")


def get_latest_session_id(user_id: int, shop_id: int):
    """
    Mengambil ID session terakhir untuk user dan shop tertentu.
    """
    try:
        conn = get_connection()
        cursor = conn.cursor()
        query = """
            SELECT id FROM scraping_sessions 
            WHERE user_id = %s AND shop_id = %s 
            ORDER BY started_at DESC LIMIT 1
        """
        cursor.execute(query, (user_id, shop_id))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result[0] if result else None
    except Error as e:
        st.error(f"Database error (get_latest_session_id): {e}")
        return None


def load_reviews_by_shop(shop_id: int):
    """
    Mengambil semua review untuk shop_id tertentu dari database
    dan mengembalikannya sebagai pandas DataFrame.
    """
    import pandas as pd

    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT
                username AS Username,
                rating AS Rating,
                tanggal AS Tanggal,
                produk AS Produk,
                review_text AS Review,
                sentiment AS Sentimen,
                confidence_score AS Confidence,
                topic AS Topik
            FROM reviews
            WHERE shop_id = %s
            ORDER BY tanggal DESC
        """
        cursor.execute(query, (shop_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        if not rows:
            return pd.DataFrame()
        return pd.DataFrame(rows)
    except Error as e:
        st.error(f"Database error (load_reviews_by_shop): {e}")
        return None


def update_reviews_analysis(session_id: int, df):
    """
    Update kolom sentiment, confidence_score, dan topic untuk reviews
    yang sudah ada di database berdasarkan session_id.
    """
    if df is None or df.empty:
        return False
    
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        updated_count = 0
        for _, row in df.iterrows():
            cursor.execute("""
                UPDATE reviews 
                SET sentiment = %s, confidence_score = %s, topic = %s
                WHERE scraping_session_id = %s 
                AND review_text = %s
                LIMIT 1
            """, (
                row.get('Sentimen'),
                row.get('Confidence'),
                row.get('Topik'),
                session_id,
                row.get('Review')
            ))
            if cursor.rowcount > 0:
                updated_count += 1
        
        conn.commit()
        cursor.close()
        conn.close()
        return updated_count > 0
    except Error as e:
        st.error(f"Database error (update_reviews_analysis): {e}")
        return False


