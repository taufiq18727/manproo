"""
Halaman Scraping Data
"""
import streamlit as st
from shopee_scraper import ShopeeScraper
from db import save_scraping_session, save_reviews, load_reviews_by_shop


def show_scraping_page():
    """Menampilkan halaman scraping"""
    st.header("📥 Ambil Data Terbaru")
    
    # Tombol Load dari Database
    col_load, _ = st.columns([1, 3])
    with col_load:
        if st.button("📥 Load Data dari Database", use_container_width=True):
            df_db = load_reviews_by_shop(st.session_state.shop_id)
            if df_db is not None and not df_db.empty:
                # Reset index mulai dari 1
                df_db.index = range(1, len(df_db) + 1)
                st.session_state.data = df_db
                st.success(f"✅ Loaded {len(df_db)} reviews dari database!")
                st.rerun()
            else:
                st.warning("Tidak ada data di database untuk shop ini.")
    
    st.divider()
    
    col_input1, col_input2 = st.columns(2)
    with col_input1:
        # Gunakan text_input dengan placeholder yang jelas
        shop_id_text = st.text_input(
            "Shop ID", 
            value="",  # Kosongkan value agar placeholder muncul
            placeholder="Masukkan ID Toko",
            key="shop_id_input"
        )
        # Konversi ke integer jika ada input, jika tidak gunakan dari session
        if shop_id_text.strip():
            shop_id_input = int(shop_id_text)
        elif st.session_state.shop_id:
            shop_id_input = st.session_state.shop_id
        else:
            shop_id_input = None
            
        # Pilihan Filter Rating Bintang
        rating_options = {
            "Semua Bintang": 0,
            "⭐️⭐️⭐️⭐️⭐️ (5 Bintang)": 5,
            "⭐️⭐️⭐️⭐️ (4 Bintang)": 4,
            "⭐️⭐️⭐️ (3 Bintang)": 3,
            "⭐️⭐️ (2 Bintang)": 2,
            "⭐️ (1 Bintang)": 1
        }
        selected_rating_label = st.selectbox("Filter Rating", list(rating_options.keys()))
        rating_filter = rating_options[selected_rating_label]
        
    with col_input2:
        input_mode = st.radio("Metode Input Jumlah", ["Slider", "Ketik Manual"], horizontal=True)
        if input_mode == "Slider":
            limit_input = st.slider("Jumlah Data Maksimal", 20, 500, 100)
        else:
            limit_input = st.number_input("Jumlah Data Maksimal", min_value=1, value=100, step=10)
    
    if st.button("Mulai Scraping", type="primary"):
        # Validasi shop_id terlebih dahulu
        if not shop_id_input:
            st.error("❌ Silakan masukkan Shop ID terlebih dahulu!")
            return
            
        scraper = ShopeeScraper(shop_id=shop_id_input, limit=limit_input, rating_filter=rating_filter)
        status_text = st.empty()
        
        # Jalankan scraping
        df = scraper.scrape(progress_callback=status_text.text)
        
        if not df.empty:
            # === VALIDASI DATA ===
            # Hapus duplikat berdasarkan username dan isi review
            df.drop_duplicates(subset=['Username', 'Review'], inplace=True)
            # Hapus review kosong (just in case)
            df = df[df['Review'].str.strip() != '']
            
            # Reset index mulai dari 1
            df.index = range(1, len(df) + 1)
            
            st.session_state.data = df
            st.success(f"✅ Berhasil mengambil {len(df)} ulasan (Valid)!")
            
            # Tampilkan SEMUA data, bukan hanya .head()
            st.dataframe(
                df, 
                use_container_width=True,
                height=400  # Atur tinggi container agar bisa scroll
            )
            
            # Info tambahan
            st.info(f"📊 Total data yang berhasil di-scrape: **{len(df)}** ulasan")
            
            # Simpan ke database
            user_id = st.session_state.get("user_id")
            if user_id:
                try:
                    session_id = save_scraping_session(
                        user_id, 
                        int(shop_id_input), 
                        limit_input, 
                        status="completed"
                    )
                    if session_id:
                        save_reviews(session_id, int(shop_id_input), df)
                        st.info(f"💾 Data tersimpan ke database (Session ID: {session_id})")
                except Exception as e:
                    st.warning(f"⚠️ Gagal menyimpan ke database: {e}")
        else:
            st.error("❌ Gagal mengambil data. Cek koneksi atau Shop ID.")