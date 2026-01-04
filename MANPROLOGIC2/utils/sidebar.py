"""
Komponen Sidebar sederhana:
- Menampilkan info akun login
- Tombol logout
- Info singkat aplikasi
"""
import streamlit as st


def render_sidebar():
    """Render sidebar dengan info akun dan aksi penting saja."""
    with st.sidebar:
        st.title("Shopee Dashboard")

        # Info akun
        username = st.session_state.get("username") or "Guest"
        shop_id = st.session_state.get("shop_id") or "-"

        st.markdown(f"👤 **{username}**")
        st.write(f"Shop ID: `{shop_id}`")

        # Tombol logout
        if st.button("🚪 Logout"):
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.session_state.shop_id = None
            st.session_state.data = None
            st.rerun()

        st.divider()
        st.info("✅ Terhubung ke Database MySQL\n\nℹ️ Gunakan tab di atas untuk Scraping, Analisis, dan Visualisasi.")
