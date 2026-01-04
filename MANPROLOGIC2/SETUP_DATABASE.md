# 📋 Panduan Setup Database MySQL untuk Shopee Dashboard

## ⚠️ ERROR: Access Denied - Solusi

Jika Anda mendapat error:
```
Database error (get_user): 1045 (28000): Access denied for user 'root'@'localhost' (using password: YES)
```

Ini berarti **password MySQL di file `secrets.toml` salah** atau file belum dibuat.

---

## 🔧 LANGKAH-LANGKAH SETUP

### 1️⃣ Buat Database di phpMyAdmin

1. Buka **phpMyAdmin** (biasanya di `http://localhost/phpmyadmin`)
2. Klik tab **"Databases"**
3. Buat database baru:
   - **Database name**: `shopee_dashboard`
   - **Collation**: `utf8mb4_unicode_ci` (default)
4. Klik **"Create"**

---

### 2️⃣ Import Struktur Tabel

1. Di phpMyAdmin, pilih database `shopee_dashboard`
2. Klik tab **"SQL"**
3. Copy-paste isi file `database_setup.sql` yang ada di folder project
4. Klik **"Go"** atau tekan **Ctrl+Enter**
5. Pastikan muncul pesan sukses

**ATAU** jalankan query SQL berikut:

```sql
USE shopee_dashboard;

CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  shop_id BIGINT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE scraping_sessions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  shop_id BIGINT NOT NULL,
  limit_value INT NOT NULL,
  status VARCHAR(50) NOT NULL DEFAULT 'completed',
  started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  completed_at TIMESTAMP NULL,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE reviews (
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
  FOREIGN KEY (scraping_session_id) REFERENCES scraping_sessions(id) ON DELETE CASCADE
);

INSERT INTO users (username, password, shop_id) VALUES
  ('admin', 'admin123', 123456789),
  ('user1', 'password1', 987654321);
```

---

### 3️⃣ Cari Password MySQL Anda

**Cara 1: Cek di phpMyAdmin**
- Saat login phpMyAdmin, biasanya password yang Anda pakai adalah password MySQL
- Jika pakai XAMPP/WAMP, biasanya password default adalah **kosong** (`""`) atau `"root"`

**Cara 2: Cek di File Konfigurasi**
- XAMPP: `C:\xampp\phpMyAdmin\config.inc.php` → cari `$cfg['Servers'][$i]['password']`
- WAMP: `C:\wamp64\apps\phpmyadmin\config.inc.php`

**Cara 3: Reset Password MySQL (jika lupa)**
- Buka Command Prompt sebagai Administrator
- Masuk ke folder MySQL: `cd C:\xampp\mysql\bin` (atau sesuai instalasi Anda)
- Jalankan:
  ```cmd
  mysql -u root
  ```
  Jika berhasil tanpa password, berarti password kosong!

---

### 4️⃣ Buat File secrets.toml

1. Buat folder `.streamlit` di home directory:
   ```
   C:\Users\MSI GAMING\.streamlit
   ```
   (Ganti `MSI GAMING` dengan username Windows Anda)

2. Buat file `secrets.toml` di dalam folder tersebut

3. Copy isi dari `secrets.toml.example` dan **GANTI password**:

```toml
[mysql]
host = "localhost"
port = 3306
database = "shopee_dashboard"
user = "root"
password = "MASUKKAN_PASSWORD_MYSQL_DI_SINI"
```

**Contoh jika password kosong:**
```toml
[mysql]
host = "localhost"
port = 3306
database = "shopee_dashboard"
user = "root"
password = ""
```

**Contoh jika password adalah "root":**
```toml
[mysql]
host = "localhost"
port = 3306
database = "shopee_dashboard"
user = "root"
password = "root"
```

---

### 5️⃣ Test Koneksi

1. Restart Streamlit app:
   ```powershell
   # Tekan Ctrl+C untuk stop
   py -m streamlit run app.py
   ```

2. Coba login dengan:
   - Username: `admin`
   - Password: `admin123`

3. Jika masih error, cek:
   - ✅ File `secrets.toml` sudah dibuat di folder `.streamlit`?
   - ✅ Password MySQL sudah benar?
   - ✅ Database `shopee_dashboard` sudah dibuat?
   - ✅ Tabel `users`, `scraping_sessions`, `reviews` sudah ada?

---

## 🐛 Troubleshooting

### Error: "No module named 'mysql.connector'"
```powershell
py -m pip install mysql-connector-python
```

### Error: "Unknown database 'shopee_dashboard'"
→ Buat database dulu di phpMyAdmin (langkah 1)

### Error: "Table 'users' doesn't exist"
→ Jalankan SQL setup (langkah 2)

### Error: "Access denied" masih muncul
→ Pastikan password di `secrets.toml` sama dengan password MySQL Anda

---

## ✅ Checklist Setup

- [ ] Database `shopee_dashboard` sudah dibuat
- [ ] Tabel `users`, `scraping_sessions`, `reviews` sudah dibuat
- [ ] File `secrets.toml` sudah dibuat di `.streamlit` folder
- [ ] Password MySQL sudah benar di `secrets.toml`
- [ ] Package `mysql-connector-python` sudah terinstall
- [ ] Streamlit app sudah di-restart

---

## 📞 Butuh Bantuan?

Jika masih error, kirimkan:
1. Screenshot error yang muncul
2. Isi file `secrets.toml` (tapi **JANGAN** kirim password asli, cukup kasih tahu apakah kosong atau tidak)

