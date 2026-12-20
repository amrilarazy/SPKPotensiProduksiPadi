import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path
import textwrap

# =========================================================
# 1. KONFIGURASI HALAMAN
st.set_page_config(
    page_title="SPK Potensi Produksi Padi",
    page_icon="🌾🏞️",
    layout="wide",
    initial_sidebar_state="expanded"
)

HIJAU = "#23865B"
HIJAU_TUA = "#17613F"
BIRU = "#3478C8"
KUNING = "#F2C94C"
TEKS = "#263D35"

# =========================================================
# 2. CSS / DESAIN APLIKASI

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F5F8F7;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #EAF4EE 0%,
        #EDF3F8 55%,
        #E7F0F7 100%
    );
    border-right: 1px solid #DCE8E1;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.2rem;
}

.brand-box {
    background: linear-gradient(
        135deg,
        #17613F 0%,
        #23865B 48%,
        #3478C8 100%
    );
    padding: 22px 18px;
    border-radius: 17px;
    color: white;
    margin-bottom: 24px;
    box-shadow: 0 7px 18px rgba(35,134,91,0.18);
}

.brand-icon {
    font-size: 34px;
    margin-bottom: 7px;
}

.brand-name {
    font-size: 25px;
    font-weight: 800;
    color: white;
}

.brand-desc {
    font-size: 11px;
    color: #E3F3EB;
    font-weight: 700;
    letter-spacing: 1px;
    margin-top: 4px;
}

.brand-caption {
    font-size: 12px;
    color: #EAF5EF;
    margin-top: 12px;
}

.nav-label {
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.2px;
    color: #718096;
    margin: 8px 0 10px 5px;
}

[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label {
    background: rgba(255,255,255,0.62);
    border: 1px solid #E0E9E4;
    border-radius: 11px;
    padding: 12px 13px;
    min-height: 48px;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
    background: #DCEBE5;
    border-color: #9CCBB2;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(100deg, #23865B, #3478C8);
    border: 1px solid transparent;
    box-shadow: 0 4px 12px rgba(35,134,91,0.20);
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) p {
    color: white !important;
    font-weight: 700;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label p {
    font-size: 15px !important;
    font-weight: 600;
    color: #315343;
}

.sidebar-info {
    background: white;
    border: 1px solid #DCE8E1;
    border-radius: 13px;
    padding: 15px;
    margin-top: 20px;
}

.sidebar-info-title {
    font-size: 13px;
    font-weight: 800;
    color: #17613F;
    margin-bottom: 9px;
}

.sidebar-info-text {
    color: #667B70;
    font-size: 12px;
    line-height: 1.9;
}

.main-title {
    font-size: 33px;
    font-weight: 800;
    color: #17613F;
    letter-spacing: -0.8px;
    margin-bottom: 3px;
}

.main-subtitle {
    font-size: 16px;
    color: #718096;
    margin-bottom: 25px;
}

.hero {
    background: linear-gradient(115deg, #17613F, #23865B 48%, #3478C8);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 24px rgba(35,134,91,0.15);
}

.hero-title {
    font-size: 26px;
    font-weight: 800;
    color: white;
    margin-bottom: 9px;
}

.hero-text {
    font-size: 15px;
    color: #E8F4ED;
    line-height: 1.8;
}

.section-title {
    color: #203B30;
    font-size: 21px;
    font-weight: 800;
    margin-top: 12px;
    margin-bottom: 7px;
}

.stat-card {
    background: white;
    border: 1px solid #E4ECE7;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(30,60,45,0.04);
}

.stat-label {
    color: #718096;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.stat-value {
    font-size: 30px;
    font-weight: 800;
    margin-top: 9px;
    line-height: 1.2;
}

.stat-note {
    font-size: 12px;
    color: #94A3B8;
    margin-top: 6px;
}

.green-value { color: #23865B; }
.blue-value { color: #3478C8; }
.yellow-value { color: #B88A13; }

.info-card {
    background: white;
    border: 1px solid #E4ECE7;
    border-radius: 15px;
    padding: 18px;
    box-shadow: 0 3px 12px rgba(30,60,45,0.035);
}

.rank-card {
    background: linear-gradient(120deg, #FFF8DF, #FFFFFF);
    border: 1px solid #F2D778;
    border-radius: 16px;
    padding: 23px;
    margin-bottom: 20px;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E4ECE7;
    border-radius: 14px;
    padding: 16px;
}

div[data-testid="stMetricLabel"] {
    font-size: 14px;
    color: #718096;
}

div[data-testid="stMetricValue"] {
    color: #17613F;
    font-weight: 800;
    font-size: 28px;
}

.stMarkdown p, .stMarkdown li {
    font-size: 15px;
    line-height: 1.75;
    color: #40564B;
}

.stButton button,
.stDownloadButton button {
    border-radius: 10px;
    font-weight: 700;
    font-size: 14px;
    min-height: 42px;
}

.stDownloadButton button {
    background: linear-gradient(100deg, #23865B, #3478C8);
    color: white;
    border: none;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #E4ECE7;
    border-radius: 12px;
    overflow: hidden;
}

div[data-testid="stExpander"] {
    background: white;
    border: 1px solid #E2EAE5;
    border-radius: 12px;
    margin-bottom: 9px;
}

div[data-testid="stExpander"] summary p {
    font-size: 15px;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 13px;
    padding: 22px 0 10px 0;
}

@media (max-width: 768px) {
    .main-title { font-size: 25px; }
    .hero-title { font-size: 21px; }
    .stat-value { font-size: 25px; }
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. HEADER APLIKASI

st.markdown(
    '<div class="main-title">🌾🏞️ SPK Potensi Produksi Padi</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subtitle">'
    'Sistem Pendukung Keputusan Penilaian Potensi Produksi Padi '
    'Menggunakan Metode TOPSIS'
    '</div>',
    unsafe_allow_html=True
)

# =========================================================
# 4. MEMBACA DATASET

BASE_DIR = Path(__file__).resolve().parent
FILE_PATH = BASE_DIR / "data" / "Data_TOPSIS.xlsx"

if not FILE_PATH.exists():
    st.error(
        "File Data_TOPSIS.xlsx tidak ditemukan. "
        "Pastikan file berada di folder data."
    )
    st.stop()

try:
    df = pd.read_excel(FILE_PATH, sheet_name=0)
except Exception as e:
    st.error(f"Gagal membaca file Excel: {e}")
    st.stop()

# =========================================================
# 5. PENYESUAIAN NAMA KOLOM

df.columns = df.columns.astype(str).str.strip()

df = df.rename(columns={
    "Kabupaten": "Kabupaten/Kota",
    "Kode Alternatif": "Alternatif",
    "Kode_Alternatif": "Alternatif",
    "C1 Luas Panen": "C1",
    "C2 Produktivitas": "C2",
    "C3 Produksi": "C3",
    "C4 Jumlah Penduduk": "C4"
})

if "Alternatif" not in df.columns:
    df.insert(0, "Alternatif", [f"A{i}" for i in range(1, len(df) + 1)])
else:
    df["Alternatif"] = df["Alternatif"].astype(str).str.strip()

required_columns = [
    "Alternatif",
    "Kabupaten/Kota",
    "Provinsi",
    "C1",
    "C2",
    "C3",
    "C4"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Kolom dataset belum lengkap: {missing_columns}")
    st.write("Kolom yang ditemukan:", df.columns.tolist())
    st.stop()

df = df[required_columns].copy()

# =========================================================
# 6. PEMBERSIHAN DATA

df["Kabupaten/Kota"] = df["Kabupaten/Kota"].astype(str).str.strip()
df["Provinsi"] = df["Provinsi"].astype(str).str.strip()

for col in ["C1", "C2", "C3", "C4"]:
    if df[col].dtype == "object":
        df[col] = (
            df[col].astype(str)
            .str.strip()
            .str.replace(",", ".", regex=False)
        )

    df[col] = pd.to_numeric(df[col], errors="coerce")

if df[required_columns].isnull().any().any():
    st.error(
        "Terdapat data kosong atau nilai numerik tidak valid. "
        "Periksa kembali dataset Excel."
    )
    st.dataframe(df[df.isnull().any(axis=1)])
    st.stop()

if (df[["C1", "C2", "C3", "C4"]] < 0).any().any():
    st.error("Nilai kriteria tidak boleh negatif.")
    st.stop()

if (df[["C1", "C2", "C3", "C4"]].sum() == 0).any():
    st.error("Terdapat kriteria yang seluruh nilainya nol.")
    st.stop()

if len(df) != 105:
    st.warning(
        f"Jumlah alternatif terbaca {len(df)} data. "
        "Jumlah yang direncanakan adalah 105 alternatif."
    )

# =========================================================
# 7. KRITERIA DAN BOBOT

kriteria = pd.DataFrame({
    "Kode": ["C1", "C2", "C3", "C4"],
    "Nama Kriteria": [
        "Luas Panen Padi",
        "Produktivitas Padi",
        "Produksi Padi",
        "Jumlah Penduduk"
    ],
    "Bobot": [0.30, 0.25, 0.30, 0.15],
    "Jenis": ["Benefit", "Benefit", "Benefit", "Cost"]
})

kolom_kriteria = ["C1", "C2", "C3", "C4"]
bobot = kriteria["Bobot"].to_numpy()
jenis = kriteria["Jenis"].tolist()

# =========================================================
# 8. FUNGSI PERHITUNGAN TOPSIS

def hitung_topsis(data):

    X = data[kolom_kriteria].astype(float).to_numpy()

    # Normalisasi matriks keputusan
    pembagi = np.sqrt((X ** 2).sum(axis=0))

    if np.any(pembagi == 0):
        raise ValueError("Ada kriteria dengan seluruh nilai nol.")

    R = X / pembagi

    # Matriks normalisasi terbobot
    Y = R * bobot

    # Solusi ideal positif dan negatif
    A_positif = []
    A_negatif = []

    for j, tipe in enumerate(jenis):

        if tipe == "Benefit":
            A_positif.append(Y[:, j].max())
            A_negatif.append(Y[:, j].min())
        else:
            A_positif.append(Y[:, j].min())
            A_negatif.append(Y[:, j].max())

    A_positif = np.array(A_positif)
    A_negatif = np.array(A_negatif)

    # Jarak solusi ideal
    D_positif = np.sqrt(
        ((Y - A_positif) ** 2).sum(axis=1)
    )

    D_negatif = np.sqrt(
        ((Y - A_negatif) ** 2).sum(axis=1)
    )

    # Nilai preferensi
    penyebut = D_positif + D_negatif

    nilai_preferensi = np.divide(
        D_negatif,
        penyebut,
        out=np.zeros_like(D_negatif),
        where=penyebut != 0
    )

    hasil = data.copy()
    hasil["D+ (Positif)"] = D_positif
    hasil["D- (Negatif)"] = D_negatif
    hasil["Nilai Preferensi"] = nilai_preferensi

    hasil = hasil.sort_values(
        "Nilai Preferensi",
        ascending=False
    ).reset_index(drop=True)

    hasil.insert(
        0,
        "Peringkat",
        range(1, len(hasil) + 1)
    )

    return hasil, R, Y, A_positif, A_negatif


try:
    (
        hasil_topsis,
        matriks_R,
        matriks_Y,
        A_positif,
        A_negatif
    ) = hitung_topsis(df)

except Exception as e:
    st.error(f"Perhitungan TOPSIS gagal: {e}")
    st.stop()

# =========================================================
# 9. FUNGSI KOMPONEN TAMPILAN

def kartu_statistik(label, nilai, catatan, warna):

    st.markdown(
        f"""
        <div class="stat-card">
            <div class="stat-label">{label}</div>
            <div class="stat-value {warna}">{nilai}</div>
            <div class="stat-note">{catatan}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def judul_bagian(judul, deskripsi=None):

    st.markdown(
        f'<div class="section-title">{judul}</div>',
        unsafe_allow_html=True
    )

    if deskripsi:
        st.caption(deskripsi)


# =========================================================
# 10. SIDEBAR NAVIGASI

with st.sidebar:

    st.markdown("""
    <div class="brand-box">
        <div class="brand-icon">🌾🏞️</div>
        <div class="brand-name">SPK PADI</div>
        <div class="brand-desc">POTENSI PRODUKSI PADI</div>
        <div class="brand-caption">
            Sistem Pendukung Keputusan
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="nav-label">MENU NAVIGASI</div>',
        unsafe_allow_html=True
    )

    menu = st.radio(
        "Navigasi",
        [
            "⌂  Dashboard",
            "▤  Data Alternatif",
            "⚖  Kriteria dan Bobot",
            "∑  Perhitungan TOPSIS",
            "🏆  Hasil Perangkingan"
        ],
        label_visibility="collapsed"
    )

    menu = menu.split("  ", 1)[1]

    st.markdown("""
    <div class="sidebar-info">
        <div class="sidebar-info-title">
            🌱 INFORMASI PENELITIAN
        </div>
        <div class="sidebar-info-text">
            Metode: TOPSIS<br>
            Data: Tahun 2024<br>
            Wilayah: 4 Provinsi<br>
            Alternatif: 105 Kabupaten/Kota
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
  
    """, unsafe_allow_html=True)

# =========================================================
# 11. DASHBOARD

if menu == "Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="hero-title">
            Selamat Datang di SPK Potensi Produksi Padi 🌾
        </div>
        <div class="hero-text">
            Sistem informasi pendukung pengambilan keputusan
            untuk menilai potensi produksi padi pada kabupaten/kota
            di Jawa Barat, Jawa Tengah, Jawa Timur, dan DI Yogyakarta
            menggunakan metode TOPSIS.
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kartu_statistik(
            "TOTAL ALTERNATIF",
            len(df),
            "Kabupaten/Kota",
            "green-value"
        )

    with c2:
        kartu_statistik(
            "TOTAL KRITERIA",
            "4",
            "Kriteria penilaian",
            "blue-value"
        )

    with c3:
        kartu_statistik(
            "JUMLAH PROVINSI",
            df["Provinsi"].nunique(),
            "Wilayah penelitian",
            "yellow-value"
        )

    with c4:
        kartu_statistik(
            "METODE ANALISIS",
            "TOPSIS",
            "Metode pengambilan keputusan",
            "green-value"
        )

    st.markdown("")

    kiri, kanan = st.columns([1.15, 0.85], gap="large")

    with kiri:

        judul_bagian(
            "📊 Distribusi Alternatif per Provinsi",
            "Jumlah kabupaten/kota yang menjadi alternatif penelitian."
        )

        rekap = (
            df.groupby("Provinsi")
            .size()
            .reset_index(name="Jumlah")
        )

        fig = px.bar(
            rekap,
            x="Provinsi",
            y="Jumlah",
            color="Provinsi",
            text="Jumlah",
            color_discrete_sequence=[
                HIJAU, BIRU, KUNING, "#77B7A0"
            ]
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig.update_layout(
            showlegend=False,
            height=340,
            margin=dict(l=10, r=10, t=20, b=10),
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(
                family="DM Sans",
                color=TEKS,
                size=13
            ),
            xaxis_title="Provinsi",
            yaxis_title="Jumlah Kabupaten/Kota",
            yaxis=dict(
                showgrid=True,
                gridcolor="#EDF2EF"
            ),
            xaxis=dict(showgrid=False)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with kanan:

        judul_bagian(
            "🏆 Alternatif Teratas",
            "Lima wilayah dengan nilai preferensi tertinggi."
        )

        top5 = hasil_topsis.head(5)

        for _, row in top5.iterrows():

            st.markdown(
                textwrap.dedent(f"""
                <div class="info-card" style="padding:13px 15px; margin-bottom:10px;">
                    <div style="display:flex;justify-content:space-between;gap:8px;">
                        <b style="color:#23865B;">
                            #{int(row['Peringkat'])} • {row['Alternatif']} — {row['Kabupaten/Kota']}
                        </b>
                        <b style="color:#3478C8;">
                            {row['Nilai Preferensi']:.4f}
                        </b>
                    </div>
                    <div style="font-size:12px;color:#94A3B8;">
                        {row['Provinsi']}
                    </div>
                </div>
                """),
                unsafe_allow_html=True
            )

    st.markdown("---")

    judul_bagian("📌 Ringkasan Penelitian")

    st.markdown("""
    Aplikasi ini menggunakan empat kriteria penilaian, yaitu
    luas panen padi, produktivitas padi, produksi padi, dan
    jumlah penduduk. Seluruh alternatif diproses menggunakan
    metode TOPSIS untuk menghasilkan nilai preferensi dan
    urutan peringkat.
    """)

# =========================================================
# 12. DATA ALTERNATIF

elif menu == "Data Alternatif":

    st.header("▤ Data Alternatif")

    st.caption(
        "Data kabupaten/kota yang digunakan dalam proses penilaian."
    )

    col1, col2 = st.columns([1, 1])

    with col1:

        daftar_provinsi = ["Semua Provinsi"] + sorted(
            df["Provinsi"].unique().tolist()
        )

        provinsi_pilihan = st.selectbox(
            "Pilih Provinsi",
            daftar_provinsi
        )

    with col2:

        pencarian = st.text_input(
            "Cari Kabupaten/Kota",
            placeholder="Ketik nama wilayah..."
        )

    data_tampil = df.copy()

    if provinsi_pilihan != "Semua Provinsi":
        data_tampil = data_tampil[
            data_tampil["Provinsi"] == provinsi_pilihan
        ]

    if pencarian:
        data_tampil = data_tampil[
            data_tampil["Kabupaten/Kota"].str.contains(
                pencarian,
                case=False,
                na=False
            )
        ]

    st.markdown(
        f"**Menampilkan {len(data_tampil)} dari {len(df)} alternatif**"
    )

    st.dataframe(
        data_tampil,
        use_container_width=True,
        hide_index=True,
        height=480
    )

    csv_data = data_tampil.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        "⬇️ Unduh Data Alternatif",
        data=csv_data,
        file_name="Data_Alternatif_Padi.csv",
        mime="text/csv"
    )

# =========================================================
# 13. KRITERIA DAN BOBOT

elif menu == "Kriteria dan Bobot":

    st.header("⚖️ Kriteria dan Bobot")

    st.caption(
        "Kriteria dan bobot yang digunakan dalam penilaian TOPSIS."
    )

    col1, col2, col3, col4 = st.columns(4)

    kartu = [
        (col1, "C1", "30%", "Luas Panen", "green-value"),
        (col2, "C2", "25%", "Produktivitas", "blue-value"),
        (col3, "C3", "30%", "Produksi", "yellow-value"),
        (col4, "C4", "15%", "Jumlah Penduduk", "green-value")
    ]

    for kolom, kode, nilai, nama, warna in kartu:
        with kolom:
            kartu_statistik(
                kode,
                nilai,
                nama,
                warna
            )

    st.markdown("")
    judul_bagian("Detail Kriteria")

    st.dataframe(
        kriteria,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Penjelasan Kriteria")

    penjelasan = [
        (
            "C1 - Luas Panen Padi",
            "Benefit",
            "Semakin luas panen, semakin tinggi nilai penilaian."
        ),
        (
            "C2 - Produktivitas Padi",
            "Benefit",
            "Semakin tinggi produktivitas, semakin tinggi nilai penilaian."
        ),
        (
            "C3 - Produksi Padi",
            "Benefit",
            "Semakin besar produksi, semakin tinggi nilai penilaian."
        ),
        (
            "C4 - Jumlah Penduduk",
            "Cost",
            "Semakin kecil jumlah penduduk, semakin tinggi nilai "
            "penilaian dalam rancangan ini."
        )
    ]

    for nama, tipe, uraian in penjelasan:
        with st.expander(f"{nama} • {tipe}"):
            st.write(uraian)

    st.info(
        f"Total bobot kriteria: "
        f"{kriteria['Bobot'].sum() * 100:.0f}%"
    )

# =========================================================
# 14. PERHITUNGAN TOPSIS
# =========================================================

elif menu == "Perhitungan TOPSIS":

    st.header("∑ Perhitungan TOPSIS")

    st.caption(
        "Tahapan perhitungan menggunakan seluruh alternatif "
        "dalam dataset."
    )

    with st.expander(
        "Tahap 1 — Matriks Keputusan",
        expanded=True
    ):

        st.write(
            "Matriks keputusan berisi nilai setiap alternatif "
            "berdasarkan empat kriteria."
        )

        st.markdown("**Rumus matriks keputusan:**")
        st.latex(r"X = [x_{ij}]_{m \times n}")
        st.caption(
            "xᵢⱼ adalah nilai alternatif ke-i pada kriteria ke-j; "
            "m adalah jumlah alternatif dan n adalah jumlah kriteria. "
            "Tahap ini menampilkan data awal sebelum normalisasi."
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    with st.expander("Tahap 2 — Matriks Normalisasi"):

        st.write(
            "Normalisasi dilakukan dengan membagi setiap nilai "
            "kriteria dengan akar jumlah kuadrat nilai pada "
            "kriteria tersebut."
        )

        st.markdown("**Rumus normalisasi matriks:**")
        st.latex(
            r"r_{ij} = \frac{x_{ij}}{"
            r"\sqrt{\sum_{i=1}^{m}x_{ij}^{2}}}"
        )
        st.caption(
            "rᵢⱼ adalah nilai ternormalisasi, sedangkan xᵢⱼ adalah "
            "nilai awal alternatif ke-i pada kriteria ke-j."
        )

        tabel_R = pd.DataFrame(
            matriks_R,
            columns=kolom_kriteria
        )
        tabel_R.insert(0, "Kabupaten/Kota", df["Kabupaten/Kota"].to_numpy())
        tabel_R.insert(0, "Alternatif", df["Alternatif"].to_numpy())

        st.dataframe(
            tabel_R.style.format(precision=4),
            use_container_width=True,
            hide_index=True
        )

    with st.expander("Tahap 3 — Matriks Normalisasi Terbobot"):

        st.write(
            "Matriks normalisasi dikalikan dengan bobot "
            "masing-masing kriteria."
        )

        st.markdown("**Rumus normalisasi terbobot:**")
        st.latex(r"y_{ij} = w_j \times r_{ij}")
        st.caption(
            "yᵢⱼ adalah nilai normalisasi terbobot, wⱼ adalah bobot "
            "kriteria ke-j, dan rᵢⱼ adalah nilai normalisasi."
        )

        tabel_Y = pd.DataFrame(
            matriks_Y,
            columns=kolom_kriteria
        )
        tabel_Y.insert(0, "Kabupaten/Kota", df["Kabupaten/Kota"].to_numpy())
        tabel_Y.insert(0, "Alternatif", df["Alternatif"].to_numpy())

        st.dataframe(
            tabel_Y.style.format(precision=4),
            use_container_width=True,
            hide_index=True
        )

    with st.expander("Tahap 4 — Solusi Ideal Positif dan Negatif"):

        st.markdown("**Rumus solusi ideal positif (A⁺):**")
        st.latex(r"A^+ = (y_1^+, y_2^+, \ldots, y_n^+)")
        st.latex(
            r"y_j^+ = \begin{cases}"
            r"\max_i(y_{ij}), & \text{jika Benefit} \\"
            r"\min_i(y_{ij}), & \text{jika Cost}"
            r"\end{cases}"
        )

        st.markdown("**Rumus solusi ideal negatif (A⁻):**")
        st.latex(r"A^- = (y_1^-, y_2^-, \ldots, y_n^-)")
        st.latex(
            r"y_j^- = \begin{cases}"
            r"\min_i(y_{ij}), & \text{jika Benefit} \\"
            r"\max_i(y_{ij}), & \text{jika Cost}"
            r"\end{cases}"
        )
        st.caption(
            "Untuk kriteria Benefit, nilai maksimum menjadi ideal positif "
            "dan minimum menjadi ideal negatif. Untuk kriteria Cost, "
            "aturan tersebut dibalik."
        )

        kiri, kanan = st.columns(2)

        with kiri:

            st.markdown("**Solusi Ideal Positif (A+)**")

            st.dataframe(
                pd.DataFrame(
                    [A_positif],
                    columns=kolom_kriteria
                ).style.format(precision=4),
                use_container_width=True,
                hide_index=True
            )

        with kanan:

            st.markdown("**Solusi Ideal Negatif (A-)**")

            st.dataframe(
                pd.DataFrame(
                    [A_negatif],
                    columns=kolom_kriteria
                ).style.format(precision=4),
                use_container_width=True,
                hide_index=True
            )

    with st.expander("Tahap 5 — Jarak Solusi Ideal"):

        st.markdown("**Jarak terhadap solusi ideal positif:**")
        st.latex(
            r"D_i^+ = \sqrt{\sum_{j=1}^{n}"
            r"(y_{ij}-y_j^+)^2}"
        )
        st.markdown("**Jarak terhadap solusi ideal negatif:**")
        st.latex(
            r"D_i^- = \sqrt{\sum_{j=1}^{n}"
            r"(y_{ij}-y_j^-)^2}"
        )
        st.caption(
            "Dᵢ⁺ adalah jarak alternatif ke-i dari solusi ideal positif, "
            "sedangkan Dᵢ⁻ adalah jaraknya dari solusi ideal negatif."
        )

        st.dataframe(
            hasil_topsis[
                [
                    "Alternatif",
                    "Kabupaten/Kota",
                    "D+ (Positif)",
                    "D- (Negatif)"
                ]
            ].style.format(precision=4),
            use_container_width=True,
            hide_index=True
        )

    with st.expander("Tahap 6 — Nilai Preferensi"):

        st.write(
            "Nilai preferensi menunjukkan kedekatan relatif setiap "
            "alternatif terhadap solusi ideal positif. Nilai yang "
            "lebih besar menunjukkan alternatif yang lebih diprioritaskan."
        )
        st.markdown("**Rumus nilai preferensi:**")
        st.latex(r"V_i = \frac{D_i^-}{D_i^- + D_i^+}")
        st.caption(
            "Vᵢ adalah nilai preferensi alternatif ke-i; Dᵢ⁻ adalah "
            "jarak ke solusi ideal negatif; Dᵢ⁺ adalah jarak ke "
            "solusi ideal positif."
        )

        st.dataframe(
            hasil_topsis[
                [
                    "Alternatif",
                    "Kabupaten/Kota",
                    "Provinsi",
                    "Nilai Preferensi"
                ]
            ].style.format({
                "Nilai Preferensi": "{:.4f}"
            }),
            use_container_width=True,
            hide_index=True
        )

    with st.expander("Tahap 7 — Perangkingan"):

        st.write(
            "Seluruh alternatif diurutkan berdasarkan nilai preferensi "
            "dari terbesar hingga terkecil. Nilai preferensi tertinggi "
            "mendapatkan peringkat pertama."
        )
        st.markdown("**Aturan pengurutan peringkat:**")
        st.latex(r"V_1 \geq V_2 \geq \cdots \geq V_m")
        st.caption(
            "Peringkat ditetapkan berdasarkan urutan menurun nilai Vᵢ. "
            "Kolom Peringkat sudah dihitung pada proses TOPSIS, sehingga "
            "tidak dibuat ulang di tahap ini."
        )

        tabel_perangkingan = hasil_topsis.sort_values(
            by="Nilai Preferensi",
            ascending=False
        )
        st.dataframe(
            tabel_perangkingan[
                [
                    "Peringkat",
                    "Alternatif",
                    "Kabupaten/Kota",
                    "Provinsi",
                    "Nilai Preferensi"
                ]
            ].style.format({"Nilai Preferensi": "{:.4f}"}),
            use_container_width=True,
            hide_index=True,
            height=500
        )

# =========================================================
# 15. HASIL PERANGKINGAN

elif menu == "Hasil Perangkingan":

    st.header("🏆 Hasil Perangkingan")

    st.caption(
        "Urutan alternatif berdasarkan nilai preferensi TOPSIS."
    )

    terbaik = hasil_topsis.iloc[0]

    # KARTU PERINGKAT TERTINGGI
    st.markdown(
        textwrap.dedent(f"""
        <div class="rank-card">
            <div style="font-size:14px;color:#9A7415;font-weight:800;letter-spacing:0.7px;">
                🌟 PERINGKAT TERTINGGI
            </div>
            <div style="font-size:28px;font-weight:800;color:#17613F;margin-top:9px;">
                {terbaik['Alternatif']} — {terbaik['Kabupaten/Kota']}
            </div>
            <div style="font-size:15px;color:#718096;margin-top:4px;">
                {terbaik['Provinsi']}
            </div>
            <div style="font-size:16px;color:#9A7415;margin-top:13px;">
                Nilai Preferensi:
                <b>{terbaik['Nilai Preferensi']:.4f}</b>
            </div>
        </div>
        """),
        unsafe_allow_html=True
    )

    judul_bagian("Tabel Hasil Perangkingan")

    tabel_hasil = hasil_topsis.copy()

    format_angka = {
        "C1": "{:,.2f}",
        "C2": "{:,.2f}",
        "C3": "{:,.2f}",
        "C4": "{:,.2f}",
        "D+ (Positif)": "{:.4f}",
        "D- (Negatif)": "{:.4f}",
        "Nilai Preferensi": "{:.4f}"
    }

    st.dataframe(
        tabel_hasil.style.format(format_angka),
        use_container_width=True,
        hide_index=True,
        height=500
    )

    csv_hasil = hasil_topsis.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        "⬇️ Unduh Hasil Perangkingan",
        data=csv_hasil,
        file_name="Hasil_Perangkingan_TOPSIS.csv",
        mime="text/csv"
    )

    st.markdown("---")

    judul_bagian("📊 Grafik 10 Alternatif Teratas")

    top10 = hasil_topsis.head(10).sort_values(
        "Nilai Preferensi",
        ascending=True
    ).copy()
    top10["Label Alternatif"] = (
        top10["Alternatif"] + " — " + top10["Kabupaten/Kota"]
    )

    fig = px.bar(
        top10,
        x="Nilai Preferensi",
        y="Label Alternatif",
        orientation="h",
        color="Nilai Preferensi",
        color_continuous_scale=[
            "#DCEFE3",
            "#77B7A0",
            "#23865B",
            "#3478C8"
        ],
        text="Nilai Preferensi"
    )

    fig.update_traces(
        texttemplate="%{text:.4f}",
        textposition="outside"
    )

    fig.update_layout(
        height=480,
        coloraxis_showscale=False,
        margin=dict(l=10, r=40, t=20, b=10),
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(
            family="DM Sans",
            color=TEKS,
            size=13
        ),
        xaxis_title="Nilai Preferensi",
        yaxis_title="Alternatif — Kabupaten/Kota",
        xaxis=dict(
            showgrid=True,
            gridcolor="#EDF2EF"
        ),
        yaxis=dict(showgrid=False)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =========================================================
# 16. FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<div class="footer">
    <b style="color:#23865B; font-size:15px;">
        🌾🏞️ SPK Potensi Produksi Padi
    </b>
    <br>
    Sistem Pendukung Keputusan Penilaian Potensi Produksi Padi
    Menggunakan Metode TOPSIS
    <br>
    Data Tahun 2024
</div>
""", unsafe_allow_html=True)
