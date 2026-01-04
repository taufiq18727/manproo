-- ==========================================
-- SQL SETUP DATABASE UNTUK SHOPEE DASHBOARD
-- ==========================================
-- Jalankan file ini di phpMyAdmin (tab SQL)
-- Pastikan sudah membuat database 'shopee_dashboard' dulu!

USE shopee_dashboard;

-- Tabel Users untuk login
CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  shop_id BIGINT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Tabel Scraping Sessions
CREATE TABLE IF NOT EXISTS scraping_sessions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  shop_id BIGINT NOT NULL,
  limit_value INT NOT NULL,
  status VARCHAR(50) NOT NULL DEFAULT 'completed',
  started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  completed_at TIMESTAMP NULL,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
  INDEX idx_user_id (user_id),
  INDEX idx_shop_id (shop_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Tabel Reviews (data utama)
CREATE TABLE IF NOT EXISTS reviews (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  scraping_session_id INT NOT NULL,
  shop_id BIGINT NOT NULL,
  username VARCHAR(255),
  rating INT,
  tanggal DATETIME,
  produk VARCHAR(255),
  review_text TEXT,
  sentiment VARCHAR(50) NULL,
  confidence_score FLOAT NULL,
  topic VARCHAR(100) NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (scraping_session_id) REFERENCES scraping_sessions(id) ON DELETE CASCADE,
  INDEX idx_shop_id (shop_id),
  INDEX idx_tanggal (tanggal),
  INDEX idx_sentiment (sentiment)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert contoh user (password masih plain text untuk demo)
-- Untuk production, sebaiknya gunakan password hash!
INSERT INTO users (username, password, shop_id) VALUES
  ('admin', 'admin123', 123456789),
  ('user1', 'password1', 987654321)
ON DUPLICATE KEY UPDATE username=username;

-- Cek apakah tabel sudah dibuat
SELECT 'Database setup completed!' AS status;

