# 📁 Struktur Project - Modular Version

## 🗂️ Struktur Folder

```
MANPROLOGIC2/
├── app.py                    # Main entry point (router utama)
├── db.py                     # Database helper functions
├── shopee_scraper.py         # Modul scraping Shopee
├── sentiment_analyzer.py     # Modul analisis sentimen
├── klasifikasi_topik.py      # Modul klasifikasi topik
├── requirements.txt          # Dependencies
│
├── pages/                    # Halaman-halaman aplikasi
│   ├── __init__.py
│   ├── login.py             # Halaman Login
│   ├── scraping.py          # Halaman Scraping Data
│   ├── analysis.py          # Halaman Analisis AI
│   └── visualization.py      # Halaman Visualisasi
│
└── utils/                    # Utility functions
    ├── __init__.py
    ├── auth.py              # Autentikasi & session management
    └── sidebar.py           # Komponen sidebar
```

---

## 📄 Penjelasan File

### 🎯 Main Files

#### `app.py`
- **Fungsi**: Entry point utama aplikasi
- **Tugas**: 
  - Setup konfigurasi halaman
  - Handle routing ke halaman yang sesuai
  - Check login status
  - Render sidebar dan tabs

#### `db.py`
- **Fungsi**: Helper functions untuk database MySQL
- **Fungsi utama**:
  - `get_connection()` - Koneksi ke MySQL
  - `get_user()` - Ambil data user
  - `save_scraping_session()` - Simpan session scraping
  - `save_reviews()` - Simpan review ke database
  - `load_reviews_by_shop()` - Load review dari database

---

### 📄 Pages (Halaman)

#### `pages/login.py`
- **Fungsi**: Halaman login
- **Fitur**:
  - Form login (username & password)
  - Validasi kredensial dari database
  - Set session state setelah login berhasil

#### `pages/scraping.py`
- **Fungsi**: Halaman scraping data Shopee
- **Fitur**:
  - Input Shop ID dan limit data
  - Scraping review dari Shopee API
  - Auto-save ke database setelah scraping

#### `pages/analysis.py`
- **Fungsi**: Halaman analisis sentimen & topik
- **Fitur**:
  - Analisis sentimen menggunakan IndoBERT
  - Klasifikasi topik review
  - Progress bar untuk tracking
  - Auto-save hasil analisis ke database
  - Download hasil sebagai CSV

#### `pages/visualization.py`
- **Fungsi**: Halaman visualisasi data
- **Fitur**:
  - KPI cards (Total Review, Rating, Sentimen Positif)
  - Pie chart distribusi sentimen
  - Bar chart topik masalah
  - Word cloud

---

### 🛠️ Utils (Utilities)

#### `utils/auth.py`
- **Fungsi**: Autentikasi & session management
- **Functions**:
  - `check_login()` - Validasi login
  - `init_session_state()` - Initialize session variables
  - `require_login()` - Decorator untuk protect pages

#### `utils/sidebar.py`
- **Fungsi**: Komponen sidebar yang reusable
- **Fitur**:
  - Info user (username, shop_id)
  - Tombol logout
  - Tombol load data dari database

---

## 🔄 Flow Aplikasi

```
1. User membuka app.py
   ↓
2. app.py check login status
   ↓
3. Jika belum login → show_login_page()
   ↓
4. Jika sudah login → render sidebar + tabs
   ↓
5. User pilih tab:
   - Tab 1 → show_scraping_page()
   - Tab 2 → show_analysis_page()
   - Tab 3 → show_visualization_page()
```

---

## ✅ Keuntungan Struktur Modular

1. **Maintainability**: Setiap halaman terpisah, mudah di-maintain
2. **Reusability**: Komponen seperti sidebar bisa dipakai di semua halaman
3. **Scalability**: Mudah menambah halaman baru tanpa mengubah file lama
4. **Readability**: Kode lebih mudah dibaca dan dipahami
5. **Testing**: Lebih mudah untuk testing per modul

---

## 🚀 Cara Menambah Halaman Baru

1. Buat file baru di folder `pages/`, contoh: `pages/reports.py`
2. Buat function `show_reports_page()` di dalamnya
3. Import di `app.py`: `from pages.reports import show_reports_page`
4. Tambahkan tab baru di `app.py`:
   ```python
   tab4 = st.tabs([..., "📊 4. Reports"])
   with tab4:
       show_reports_page()
   ```

---

## 📝 Notes

- Semua halaman harus import dari `utils.auth` untuk check login
- Gunakan `st.session_state` untuk share data antar halaman
- Database operations dilakukan melalui `db.py` untuk konsistensi

