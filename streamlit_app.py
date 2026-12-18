
import streamlit as st

st.set_page_config(
    page_title="SoluCheck",
    page_icon="🧪",
    layout="wide"
)

# ============================
# DESAIN WEBSITE
# ============================

st.markdown("""
<style>

.stApp {
    background-color: #F8F6F0;
}

header {
    background-color: transparent;
}

h1, h2, h3, h4 {
    color: #24466B;
}

p {
    color: #52677E;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #DCEBFA;
    min-width: 280px;
    max-width: 280px;
}

[data-testid="stSidebar"] p {
    color: #24466B;
    font-size: 18px;
}

[data-testid="stSidebar"] label {
    color: #24466B;
    font-size: 17px !important;
    font-weight: 600;
}

[data-testid="stSidebar"] h1 {
    font-size: 30px;
    color: #24466B;
}

/* TOMBOL */

.stButton > button {
    background-color: #24466B;
    color: white;
    border-radius: 12px;
    border: none;
    height: 45px;
    font-size: 16px;
}

.stButton > button:hover {
    background-color: #416F9D;
    color: white;
}

/* INPUT */

.stTextInput input {
    border-radius: 12px;
    border: 1px solid #C7D9EA;
}

.stSelectbox div[data-baseweb="select"] {
    border-radius: 12px;
}

/* KARTU */

.kartu {
    background-color: white;
    padding: 20px;
    border-radius: 17px;
    border: 1px solid #E5EAF0;
    margin-bottom: 15px;
}

.kartu-biru {
    background-color: #DCEBFA;
    padding: 20px;
    border-radius: 17px;
    margin-bottom: 15px;
}

.kartu-kuning {
    background-color: #FFF0D7;
    padding: 20px;
    border-radius: 17px;
    margin-bottom: 15px;
}

.kartu-ungu {
    background-color: #EBE5F8;
    padding: 20px;
    border-radius: 17px;
    margin-bottom: 15px;
}

/* HEADER HOME */

.hero {
    background: linear-gradient(120deg, #CBE5FC, #E8F4FF);
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #D6E8F7;
    margin-bottom: 20px;
}

.hero h1 {
    font-size: 40px;
    color: #173B65;
}

.hero p {
    font-size: 16px;
    color: #365675;
}

/* TAMAN */

.taman {
    background: linear-gradient(
        to bottom,
        #DCEEFF 0%,
        #EAF5FF 55%,
        #D8EABF 56%,
        #BBD99B 100%
    );
    padding: 18px;
    border-radius: 18px;
    text-align: center;
    font-size: 25px;
}

/* GARIS */

hr {
    border-color: #DCE4EB;
}

</style>
""", unsafe_allow_html=True)


# ============================
# DATABASE SENYAWA
# ============================

pelarut = [
    "Air (H2O)",
    "Etanol",
    "Aseton",
    "n-Heksana"
]

data_senyawa = {

    "NaCl": {
        "nama": "Natrium Klorida",
        "jenis": "Senyawa ionik",
        "kation": "Na+",
        "anion": "Cl-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Sedikit larut",
            "Aseton": "Sedikit larut",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Natrium klorida merupakan senyawa ionik yang mudah larut dalam air."
    },

    "KNO3": {
        "nama": "Kalium Nitrat",
        "jenis": "Senyawa ionik",
        "kation": "K+",
        "anion": "NO3-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Sedikit larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Garam nitrat pada umumnya larut dalam air."
    },

    "AgCl": {
        "nama": "Perak Klorida",
        "jenis": "Senyawa ionik",
        "kation": "Ag+",
        "anion": "Cl-",
        "kelarutan": {
            "Air (H2O)": "Tidak larut",
            "Etanol": "Data belum tersedia",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "AgCl merupakan salah satu pengecualian aturan umum kelarutan klorida."
    },

    "BaSO4": {
        "nama": "Barium Sulfat",
        "jenis": "Senyawa ionik",
        "kation": "Ba2+",
        "anion": "SO4 2-",
        "kelarutan": {
            "Air (H2O)": "Tidak larut",
            "Etanol": "Data belum tersedia",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Barium sulfat termasuk senyawa yang sukar larut dalam air."
    },

    "CaCO3": {
        "nama": "Kalsium Karbonat",
        "jenis": "Senyawa ionik",
        "kation": "Ca2+",
        "anion": "CO3 2-",
        "kelarutan": {
            "Air (H2O)": "Tidak larut",
            "Etanol": "Tidak larut",
            "Aseton": "Tidak larut",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Sebagian besar garam karbonat tidak larut dalam air."
    },

    "NaOH": {
        "nama": "Natrium Hidroksida",
        "jenis": "Senyawa ionik",
        "kation": "Na+",
        "anion": "OH-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Natrium hidroksida merupakan basa kuat yang mudah larut dalam air."
    },

    "Ca(OH)2": {
        "nama": "Kalsium Hidroksida",
        "jenis": "Senyawa ionik",
        "kation": "Ca2+",
        "anion": "OH-",
        "kelarutan": {
            "Air (H2O)": "Sedikit larut",
            "Etanol": "Tidak larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Kalsium hidroksida memiliki kelarutan terbatas dalam air."
    },

    "CuSO4": {
        "nama": "Tembaga(II) Sulfat",
        "jenis": "Senyawa ionik",
        "kation": "Cu2+",
        "anion": "SO4 2-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Sedikit larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Tembaga(II) sulfat merupakan garam sulfat yang larut dalam air."
    },

    "KI": {
        "nama": "Kalium Iodida",
        "jenis": "Senyawa ionik",
        "kation": "K+",
        "anion": "I-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Kalium iodida merupakan garam yang mudah larut dalam air."
    },

    "I2": {
        "nama": "Iodin",
        "jenis": "Senyawa molekuler",
        "kation": "-",
        "anion": "-",
        "kelarutan": {
            "Air (H2O)": "Sedikit larut",
            "Etanol": "Larut",
            "Aseton": "Larut",
            "n-Heksana": "Larut"
        },
        "keterangan": "Iodin merupakan molekul nonpolar yang dapat larut dalam beberapa pelarut organik."
    },

    "C12H22O11": {
        "nama": "Sukrosa",
        "jenis": "Senyawa molekuler",
        "kation": "-",
        "anion": "-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Sedikit larut",
            "Aseton": "Tidak larut",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Sukrosa memiliki banyak gugus hidroksil yang dapat berinteraksi dengan air."
    },

    "C6H12O6": {
        "nama": "Glukosa",
        "jenis": "Senyawa molekuler",
        "kation": "-",
        "anion": "-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Sedikit larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Glukosa memiliki banyak gugus hidroksil sehingga mudah berinteraksi dengan air."
    }

}


# ============================
# SIDEBAR
# ============================

st.sidebar.markdown("# 🧪 SoluCheck")
st.sidebar.markdown("### your little chemistry space ♡")
st.sidebar.markdown("---")

st.sidebar.markdown("### 🌼 EXPLORE MENU")

menu = st.sidebar.radio(
    "Pilih halaman:",
    [
        "Home",
        "Solubility Checker",
        "Solubility Rules",
        "Compound Library"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("🌷 Made for curious minds ✨")


# ============================
# HOME
# ============================

if menu == "Home":

    st.markdown("""
    <div class="hero">
        <h1>☀️ Welcome to SoluCheck!</h1>
        <p>Your Little Chemistry Garden 🌼</p>
        <p>Explore Chemical Compounds and Discover Their Solubility.</p>
        <p>SoluCheck membantu kamu mengenali ion dan
        memprediksi kelarutan senyawa kimia!</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="taman">
        ☁️ &nbsp; ☀️ &nbsp; ☁️
        <br><br>
        🌷 &nbsp; 🌿 &nbsp; 🌼 &nbsp; 🌱 &nbsp; 🌻
        <br>
        <b style="color:#31583A;">Chemistry can be fun!</b>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("🌸 Explore SoluCheck")

    kolom1, kolom2, kolom3 = st.columns(3)

    with kolom1:
        st.markdown("""
        <div class="kartu-biru">
            <h2>⚗️</h2>
            <h4>Ion Identification</h4>
            <p>Mengenali kation dan anion pada senyawa ionik.</p>
        </div>
        """, unsafe_allow_html=True)

    with kolom2:
        st.markdown("""
        <div class="kartu-kuning">
            <h2>🧪</h2>
            <h4>Solubility Check</h4>
            <p>Melihat prediksi kelarutan senyawa dalam pelarut.</p>
        </div>
        """, unsafe_allow_html=True)

    with kolom3:
        st.markdown("""
        <div class="kartu-ungu">
            <h2>📚</h2>
            <h4>Compound Library</h4>
            <p>Menjelajahi daftar senyawa dan informasinya.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.info(
        "Tips: Pilih menu Solubility Checker untuk mulai "
        "memeriksa kelarutan senyawa."
    )


# ============================
# SOLUBILITY CHECKER
# ============================

elif menu == "Solubility Checker":

    st.title("🧪 Solubility Checker")

    st.write(
        "Masukkan rumus kimia senyawa dan pilih pelarut "
        "untuk melihat hasil prediksi kelarutannya."
    )

    st.markdown("---")

    rumus = st.text_input(
        "Masukkan rumus kimia:",
        placeholder="Contoh: NaCl atau KNO3"
    )

    pilihan_pelarut = st.selectbox(
        "Pilih pelarut:",
        pelarut
    )

    if st.button("🔍 Cek Kelarutan", use_container_width=True):

        rumus = rumus.replace("₀", "0")
        rumus = rumus.replace("₁", "1")
        rumus = rumus.replace("₂", "2")
        rumus = rumus.replace("₃", "3")
        rumus = rumus.replace("₄", "4")
        rumus = rumus.replace("₅", "5")
        rumus = rumus.replace("₆", "6")
        rumus = rumus.replace("₇", "7")
        rumus = rumus.replace("₈", "8")
        rumus = rumus.replace("₉", "9")

        rumus = rumus.strip()

        if rumus in data_senyawa:

            senyawa = data_senyawa[rumus]
            hasil = senyawa["kelarutan"][pilihan_pelarut]

            st.success("Senyawa berhasil ditemukan!")

            st.markdown("### Informasi Senyawa")

            kolom1, kolom2 = st.columns(2)

            with kolom1:
                st.markdown('<div class="kartu-biru">', unsafe_allow_html=True)
                st.write("**Nama Senyawa**")
                st.subheader(senyawa["nama"])
                st.write("Rumus:", rumus)
                st.markdown("</div>", unsafe_allow_html=True)

            with kolom2:
                st.markdown('<div class="kartu-kuning">', unsafe_allow_html=True)
                st.write("**Jenis Senyawa**")
                st.subheader(senyawa["jenis"])
                st.markdown("</div>", unsafe_allow_html=True)

            if senyawa["jenis"] == "Senyawa ionik":

                kolom3, kolom4 = st.columns(2)

                with kolom3:
                    st.markdown('<div class="kartu">', unsafe_allow_html=True)
                    st.write("**Kation**")
                    st.subheader(senyawa["kation"])
                    st.markdown("</div>", unsafe_allow_html=True)

                with kolom4:
                    st.markdown('<div class="kartu">', unsafe_allow_html=True)
                    st.write("**Anion**")
                    st.subheader(senyawa["anion"])
                    st.markdown("</div>", unsafe_allow_html=True)

            else:
                st.info("Kation dan anion tidak berlaku untuk senyawa molekuler.")

            st.markdown("---")
            st.subheader("🌼 Hasil Prediksi Kelarutan")

            st.markdown('<div class="kartu-biru">', unsafe_allow_html=True)

            st.write("**Pelarut yang dipilih:**", pilihan_pelarut)
            st.subheader(hasil)

            st.markdown("</div>", unsafe_allow_html=True)

            if hasil == "Data belum tersedia":
                st.warning("Data kelarutan untuk kombinasi ini belum tersedia.")

            st.write("**Keterangan:**")
            st.write(senyawa["keterangan"])

        else:
            st.error(
                "Senyawa tidak ditemukan dalam database. "
                "Silakan periksa kembali rumus kimia."
            )


# ============================
# SOLUBILITY RULES
# ============================

elif menu == "Solubility Rules":

    st.title("📚 Solubility Rules")

    st.write(
        "Berikut merupakan aturan umum kelarutan "
        "senyawa ionik dalam air."
    )

    st.markdown("---")

    st.markdown("""
    <div class="kartu-biru">
        <h4>1. Golongan IA</h4>
        <p>Garam yang mengandung ion golongan IA umumnya larut.</p>
    </div>

    <div class="kartu-kuning">
        <h4>2. Nitrat (NO3-)</h4>
        <p>Semua garam nitrat umumnya larut dalam air.</p>
    </div>

    <div class="kartu-ungu">
        <h4>3. Klorida (Cl-)</h4>
        <p>Sebagian besar garam klorida larut, kecuali beberapa senyawa seperti AgCl.</p>
    </div>

    <div class="kartu-biru">
        <h4>4. Sulfat (SO4 2-)</h4>
        <p>Sebagian besar garam sulfat larut, dengan beberapa pengecualian seperti BaSO4.</p>
    </div>

    <div class="kartu-kuning">
        <h4>5. Karbonat (CO3 2-)</h4>
        <p>Sebagian besar garam karbonat tidak larut, kecuali garam golongan IA dan NH4+.</p>
    </div>

    <div class="kartu-ungu">
        <h4>6. Hidroksida (OH-)</h4>
        <p>Sebagian besar hidroksida tidak larut, kecuali hidroksida golongan IA.</p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "Catatan: Aturan ini digunakan untuk memprediksi "
        "kelarutan senyawa ionik dalam air."
    )


# ============================
# COMPOUND LIBRARY
# ============================

elif menu == "Compound Library":

    st.title("📖 Compound Library")

    st.write(
        "Cari dan pelajari senyawa yang tersedia dalam database SoluCheck."
    )

    st.markdown("---")

    pencarian = st.text_input(
        "Cari senyawa:",
        placeholder="Masukkan nama atau rumus kimia..."
    )

    jumlah = 0

    for rumus in data_senyawa:

        senyawa = data_senyawa[rumus]
        nama = senyawa["nama"]

        if pencarian.lower() in nama.lower() or pencarian.lower() in rumus.lower():

            jumlah = jumlah + 1

            st.markdown('<div class="kartu">', unsafe_allow_html=True)

            st.subheader("🧪 " + nama)

            st.write("**Rumus kimia:**", rumus)
            st.write("**Jenis senyawa:**", senyawa["jenis"])
            st.write(
                "**Kelarutan dalam air:**",
                senyawa["kelarutan"]["Air (H2O)"]
            )

            st.write("**Keterangan:**", senyawa["keterangan"])

            st.markdown("</div>", unsafe_allow_html=True)

    if jumlah == 0:
        st.warning("Senyawa tidak ditemukan dalam database.")


# ============================
# FOOTER
# ============================

st.markdown("---")

st.markdown(
    "<center><p>🌷 SoluCheck | Your Little Chemistry Garden 🌷</p></center>",
    unsafe_allow_html=True
)
