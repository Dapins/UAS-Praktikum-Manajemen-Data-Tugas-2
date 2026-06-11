import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

# 1. KONFIGURASI HALAMAN
st.set_page_config(page_title="Analisis Pembaca Komik", page_icon="📊", layout="wide")

# 2. CUSTOM CSS (TEMA CERAH + EFEK HOVER + FIX KOTAK INPUT & DROPDOWN)
st.markdown("""
    <style>
    /* Latar belakang utama aplikasi */
    .stApp {
        background-color: #F8F9FA;
    }
    
    /* Memaksa semua teks utama menjadi gelap agar kontras dan mudah dibaca */
    h1, h2, h3, h4, h5, h6, p, span, label, div {
        color: #212529;
    }

    /* Judul utama diberi aksen biru */
    h1 { color: #007BFF !important; font-weight: bold; }
    
    /* Gaya Sidebar */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 2px solid #E9ECEF;
    }

    /* =========================================================
       ✨ EFEK HOVER PADA PANEL FILTER LUAR
       ========================================================= */
    div[data-testid="stSelectbox"] {
        padding: 8px;
        border-radius: 8px;
        transition: background-color 0.3s ease, transform 0.3s ease;
    }
    div[data-testid="stSelectbox"]:hover {
        background-color: #E9F2FA; 
        transform: translateX(4px); 
    }
    
    /* =========================================================
       ✨ FIX KOTAK INPUT DASAR (YANG GELAP MENJADI PUTIH)
       ========================================================= */
    /* Menargetkan kotak dasar tempat teks terpilih berada */
    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #DEE2E6 !important;
        border-radius: 8px !important;
    }
    /* Memastikan teks di dalam kotak tersebut benar-benar hitam/gelap */
    div[data-baseweb="select"] > div * {
        color: #212529 !important;
    }
    /* Saat kursor menyorot tepat di kotak dropdown */
    div[data-baseweb="select"] > div:hover {
        border-color: #007BFF !important;
        box-shadow: 0px 4px 8px rgba(0, 123, 255, 0.15) !important;
        cursor: pointer;
    }

    /* =========================================================
       ✨ PERBAIKAN WARNA DROPDOWN MENU (DAFTAR PILIHAN ITEM)
       ========================================================= */
    /* Latar belakang kotak daftar pilihan (popover) */
    div[data-baseweb="popover"] > div, ul[data-baseweb="menu"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E9ECEF !important;
        border-radius: 8px !important;
    }
    /* Warna teks pada setiap baris pilihan */
    li[role="option"] {
        color: #212529 !important;
        background-color: #FFFFFF !important;
        font-weight: 500;
    }
    /* Warna saat kursor menyorot salah satu pilihan di dalam daftar */
    li[role="option"]:hover, li[aria-selected="true"] {
        background-color: #E9F2FA !important; /* Biru pastel cerah */
        color: #007BFF !important; /* Teks berubah biru terang */
    }
    /* ========================================================= */

    /* Card Metrics (Statistik Atas) */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        border-radius: 10px;
        padding: 15px 20px;
        border-left: 5px solid #007BFF;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        box-shadow: 0px 6px 15px rgba(0, 123, 255, 0.2);
    }
    div[data-testid="stMetricValue"] > div {
        color: #007BFF !important; 
        font-weight: bold;
    }

    /* Tab Menu */
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] {
        background-color: #E9ECEF;
        border-radius: 8px 8px 0px 0px;
        border: 1px solid #DEE2E6;
        transition: all 0.3s ease;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #DDE2E6;
    }
    .stTabs [aria-selected="true"] { background-color: #007BFF !important; }
    .stTabs [aria-selected="true"] * { color: #FFFFFF !important; }

    /* Kotak Insight (Alert Box) */
    .stAlert {
        background-color: #E2E3E5 !important;
        border: 1px solid #007BFF !important;
    }
    .stAlert * { color: #004085 !important; }
    </style>
""", unsafe_allow_html=True)

# 3. LOAD DATA
@st.cache_data
def load_data():
    provinsi = ['DKI Jakarta', 'Jawa Barat', 'Jawa Timur', 'Jawa Tengah', 'Banten']
    jenis = ['Manga', 'Manhwa', 'Manhua']
    genre = ['Action', 'Romance', 'Comedy', 'Fantasy']
    
    np.random.seed(42)
    n = 500
    
    df = pd.DataFrame({
        'Provinsi': np.random.choice(provinsi, n),
        'Jenis_Komik': np.random.choice(jenis, n, p=[0.4, 0.35, 0.25]),
        'Genre': np.random.choice(genre, n),
        'Frekuensi_Bulanan': np.random.randint(1, 50, n),
        'Usia': np.random.randint(15, 40, n),
        'Platform': np.random.choice(['Webtoon', 'MangaDex', 'Komikcast'], n)
    })
    return df

df = load_data()

# 4. HEADER APLIKASI
st.markdown("<h1 style='text-align: center;'>📊 Statistik Pembaca Komik Indonesia</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6C757D !important;'>Dashboard Analitik Demografi & Tren Membaca Komik</p>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# 5. SIDEBAR FILTER
st.sidebar.markdown("### 🔍 Filter Panel")
sel_provinsi = st.sidebar.selectbox("Pilih Provinsi", ['Semua'] + sorted(df['Provinsi'].unique().tolist()))
sel_jenis = st.sidebar.selectbox("Pilih Jenis Komik", ['Semua'] + sorted(df['Jenis_Komik'].unique().tolist()))

# Logika Filter
df_filtered = df.copy()
if sel_provinsi != 'Semua':
    df_filtered = df_filtered[df_filtered['Provinsi'] == sel_provinsi]
if sel_jenis != 'Semua':
    df_filtered = df_filtered[df_filtered['Jenis_Komik'] == sel_jenis]

# 6. METRICS (Dashboard Utama)
st.markdown("#### 📌 Statistik Utama")
m1, m2, m3 = st.columns(3)
m1.metric("Total Responden", f"{len(df_filtered)} Orang")
m2.metric("Avg. Frekuensi", f"{df_filtered['Frekuensi_Bulanan'].mean():.1f}x /Bln")
m3.metric("Rata-rata Usia", f"{df_filtered['Usia'].mean():.1f} Thn")

st.markdown("<br>", unsafe_allow_html=True)

# 7. VISUALISASI GRAFIK
tab1, tab2, tab3 = st.tabs(["📈 Tren Frekuensi", "🌟 Popularitas", "📋 Data Responden"])

color_primary = '#007BFF'
color_secondary = '#17A2B8'
color_scale = ['#007BFF', '#28A745', '#FFC107', '#DC3545']

layout_config = dict(
    template="plotly_white", 
    plot_bgcolor='rgba(0,0,0,0)', 
    paper_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#212529'),
    margin=dict(t=50, b=20, l=20, r=20)
)

with tab1:
    col_a, col_b = st.columns(2)
    with col_a:
        freq_provinsi = df_filtered.groupby('Provinsi')['Frekuensi_Bulanan'].mean().reset_index()
        fig1 = px.bar(freq_provinsi, x='Provinsi', y='Frekuensi_Bulanan', 
                     title="Rata-rata Frekuensi Membaca per Provinsi",
                     color_discrete_sequence=[color_primary])
        fig1.update_layout(**layout_config)
        st.plotly_chart(fig1, use_container_width=True, theme=None) 
    
    with col_b:
        fig2 = px.histogram(df_filtered, x='Frekuensi_Bulanan', 
                           title="Distribusi Frekuensi Membaca",
                           color_discrete_sequence=[color_secondary])
        fig2.update_layout(**layout_config)
        st.plotly_chart(fig2, use_container_width=True, theme=None)

with tab2:
    col_c, col_d = st.columns(2)
    with col_c:
        genre_count = df_filtered['Genre'].value_counts().reset_index()
        fig3 = px.pie(genre_count, values='count', names='Genre', 
                     title="Dominasi Genre",
                     color_discrete_sequence=px.colors.sequential.Blues_r)
        fig3.update_layout(**layout_config)
        st.plotly_chart(fig3, use_container_width=True, theme=None)
        
    with col_d:
        platform_count = df_filtered['Platform'].value_counts().reset_index()
        fig4 = px.bar(platform_count, x='Platform', y='count', 
                     title="Platform Terfavorit",
                     color='Platform', color_discrete_sequence=color_scale)
        fig4.update_layout(showlegend=False, **layout_config)
        st.plotly_chart(fig4, use_container_width=True, theme=None)

with tab3:
    st.markdown("#### 📄 Detail Data")
    st.dataframe(df_filtered, use_container_width=True)
    csv = df_filtered.to_csv(index=False)
    st.download_button("📥 Download Report (CSV)", csv, "report_komik.csv", "text/csv")

# 8. INSIGHTS FOOTER
st.markdown("---")
col_in1, col_in2 = st.columns(2)
with col_in1:
    st.info(f"💡 **Insight Provinsi:** Pembaca paling aktif berasal dari **{df_filtered['Provinsi'].mode()[0]}**.")
with col_in2:
    st.info(f"🎯 **Insight Genre:** Genre **{df_filtered['Genre'].mode()[0]}** menjadi favorit utama pembaca.")

st.markdown("<p style='text-align: center; color: #ADB5BD !important; font-size: 12px;'>Aplikasi Analitik Data v3.4 - Full White UI Fix</p>", unsafe_allow_html=True)
