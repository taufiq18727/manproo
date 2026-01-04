"""
Halaman Login - Dark Mode Premium
"""
import streamlit as st
from utils.auth import check_login, init_session_state


def show_login_page():
    """Menampilkan halaman login dengan tema dark mode"""
    init_session_state()
    
    # Custom CSS untuk dark mode yang cantik
    st.markdown("""
        <style>
        /* Background gradient */
        .stApp {
            background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        }
        
        /* Card container - Compact */
        .login-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 1.5rem 2rem;
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            max-width: 350px;
            margin: 0 auto;
        }
        
        /* Title styling - Smaller */
        .login-title {
            color: #ffffff;
            font-size: 1.8rem;
            font-weight: 700;
            text-align: center;
            margin-bottom: 0.3rem;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .login-subtitle {
            color: rgba(255, 255, 255, 0.7);
            text-align: center;
            margin-bottom: 1.2rem;
            font-size: 0.9rem;
        }
        
        /* Input fields - Compact */
        .stTextInput > div > div > input {
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 10px;
            color: #ffffff;
            padding: 0.6rem 0.9rem;
            font-size: 0.95rem;
            transition: all 0.3s ease;
        }
        
        .stTextInput > div > div > input:focus {
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid #667eea;
            box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
        }
        
        .stTextInput > label {
            color: rgba(255, 255, 255, 0.9);
            font-weight: 500;
            font-size: 0.95rem;
            margin-bottom: 0.5rem;
        }
        
        /* Button styling - Compact */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0.6rem 1.5rem;
            font-size: 1rem;
            font-weight: 600;
            width: 100%;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px 0 rgba(102, 126, 234, 0.4);
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px 0 rgba(102, 126, 234, 0.6);
        }
        
        .stButton > button:active {
            transform: translateY(0);
        }
        
        /* Icon styling - Smaller */
        .login-icon {
            text-align: center;
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
        }
        
        /* Error message */
        .stAlert {
            background: rgba(239, 68, 68, 0.1);
            border: 1px solid rgba(239, 68, 68, 0.3);
            border-radius: 12px;
            color: #fca5a5;
        }
        
        /* Form spacing */
        .stForm {
            background: transparent;
            border: none;
            padding: 0;
        }
        
        /* Hide Streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        </style>
    """, unsafe_allow_html=True)
    
    # Spacer untuk centering vertikal
    st.markdown("<div style='margin-top: 5vh;'></div>", unsafe_allow_html=True)
    
    # Container utama
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
            <div class='login-card'>
                <div class='login-icon'>🔐</div>
                <h1 class='login-title'>Dashboard Analisis</h1>
                <p class='login-subtitle'>Silakan masuk untuk melanjutkan</p>
            </div>
        """, unsafe_allow_html=True)
        
        with st.form("login_form"):
            st.markdown("<div style='margin-top: -0.5rem;'></div>", unsafe_allow_html=True)
            
            user = st.text_input("👤 Username", placeholder="Masukkan username Anda")
            pwd = st.text_input("🔑 Password", type="password", placeholder="Masukkan password Anda")
            
            st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
            submit = st.form_submit_button("🚀 Masuk")
            
            if submit:
                if not user or not pwd:
                    st.error("⚠️ Username dan Password harus diisi!")
                else:
                    user_info = check_login(user, pwd)
                    if user_info:
                        st.session_state.logged_in = True
                        st.session_state.user_id = user_info['id']
                        st.session_state.username = user_info['username']
                        st.session_state.shop_id = user_info['shop_id']
                        st.success("✅ Login berhasil! Mengalihkan...")
                        st.rerun()
                    else:
                        st.error("❌ Username atau Password salah!")
        
        # Footer - Compact
        st.markdown("""
            <div style='text-align: center; margin-top: 1rem; color: rgba(255, 255, 255, 0.5); font-size: 0.75rem;'>
                <p>© 2024 Dashboard Analisis</p>
            </div>
        """, unsafe_allow_html=True)