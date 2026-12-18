
import streamlit as st

st.set_page_config(
    page_title="SoluCheck",
    page_icon="🧪",
    layout="wide"
)

# =====================================
# 1. PENGATURAN TAMPILAN
# =====================================

st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background-color: #FFFDF8;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #D9ECFF;
    min-width: 275px;
    max-width: 275px;
}

[data-testid="stSidebar"] h1 {
    color: #203D64;
    font-size: 32px;
}

[data-testid="stSidebar"] p {
    color: #203D64;
    font-size: 17px;
}

/* MENU SIDEBAR */
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 12px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: white;
    padding: 12px 15px;
    border-radius: 30px;
    border: 1px solid #E6EDF5;
    font-size: 16px !important;
    font-weight: 600;
    color: #203D64;
}

/* JUDUL */
h1, h2, h3, h4 {
    color: #203D64;
}

/* TOMBOL */
.stButton > button {
    background-color: #203D64;
    color: white;
    border-radius: 12px;
    border: none;
    height: 45px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #416B99;
    color: white;
}

/* INPUT */
.stTextInput input {
    border-radius: 12px;
    border: 1px solid #C8D9EA;
    background-color: white;
}

.stSelectbox div[data-baseweb="select"] {
    border-radius: 12px;
}

/* HERO */
.hero {
    background-color: #DCEEFF;
    padding: 30px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 20px;
}

.hero h1 {
    font-size: 54px;
    color: #203D64;
    margin-bottom: 5px;
}

.hero p {
    color: #294C70;
    font-size: 17px;
}

/* SUBTITLE */
.subtitle {
    background-color: #E4F0FF;
    padding: 12px;
    border-radius: 30px;
    text-align: center;
    color: #203D64;
    font-size: 17px;
    font-weight: 600;
    margin-bottom: 20px;
}

/* KOTAK INFORMASI */
.info-box {
    background-color: #FFF4D9;
    border: 2px solid #F5DFA0;
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    color: #29466B;
    font-size: 18px;
    margin-bottom: 25px;
}

.card-blue {
    background-color: #DCEBFF;
    padding: 22px;
    border-radius: 22px;
    text-align: center;
    min-height: 205px;
    border: 1px solid #C7DDF6;
}

.card-peach {
    background-color: #FFEBD6;
    padding: 22px;
    border-radius: 22px;
    text-align: center;
    min-height: 205px;
    border: 1px solid #F5DCC0;
}

.card-purple {
    background-color: #EEE6FA;
    padding: 22px;
    border-radius: 22px;
    text-align: center;
    min-height: 205px;
    border: 1px solid #DED1F0;
}

.card-blue h2,
.card-peach h2,
.card-purple h2 {
    font-size: 38px;
}

.card-blue h3,
.card-peach h3,
.card-purple h3 {
    font-size: 20px;
    color: #203D64;
}

/* KARTU HASIL */
.result-box {
    background-color: white;
    border: 1px solid #DCE6EF;
    padding: 20px;
    border-radius: 16px;
    margin-bottom: 12px;
}

/* TAMAN BAGIAN BAWAH */
.garden {
    background: linear-gradient(
        to bottom,
        #EAF5FF 0%,
        #EAF5FF 35%,
        #D9EABD 36%,
        #B9D990 100%
    );
    padding: 25px 10px;
    border-radius: 20px;
    text-align: center;
    margin-top: 30px;
    font-size: 28px;
}

.garden p {
    color: #385C3C;
    font-size: 17px;
    font-weight: bold;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #71849A;
    padding: 15px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# 2. DATABASE SENYAWA
# =====================================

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
    },
    "Na2CO3": {
        "nama": "Natrium Karbonat",
        "jenis": "Senyawa ionik",
        "kation": "Na+",
        "anion": "CO3 2-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Data belum tersedia",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Natrium karbonat merupakan garam karbonat yang larut dalam air."
    },

    "NH4Cl": {
        "nama": "Amonium Klorida",
        "jenis": "Senyawa ionik",
        "kation": "NH4+",
        "anion": "Cl-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Sedikit larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Amonium klorida merupakan garam amonium yang larut dalam air."
    },

    "PbI2": {
        "nama": "Timbal(II) Iodida",
        "jenis": "Senyawa ionik",
        "kation": "Pb2+",
        "anion": "I-",
        "kelarutan": {
            "Air (H2O)": "Tidak larut",
            "Etanol": "Data belum tersedia",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Timbal(II) iodida memiliki kelarutan rendah dalam air."
    },

    "Mg(OH)2": {
        "nama": "Magnesium Hidroksida",
        "jenis": "Senyawa ionik",
        "kation": "Mg2+",
        "anion": "OH-",
        "kelarutan": {
            "Air (H2O)": "Tidak larut",
            "Etanol": "Tidak larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Magnesium hidroksida merupakan basa yang sukar larut dalam air."
    },

    "FeCl3": {
        "nama": "Besi(III) Klorida",
        "jenis": "Senyawa ionik",
        "kation": "Fe3+",
        "anion": "Cl-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Besi(III) klorida merupakan garam klorida yang larut dalam air."
    },

    "CH3COONa": {
        "nama": "Natrium Asetat",
        "jenis": "Senyawa ionik",
        "kation": "Na+",
        "anion": "CH3COO-",
        "kelarutan": {
            "Air (H2O)": "Larut",
            "Etanol": "Larut",
            "Aseton": "Data belum tersedia",
            "n-Heksana": "Tidak larut"
        },
        "keterangan": "Natrium asetat merupakan garam natrium yang larut dalam air."
    },

    "C10H8": {
        "nama": "Naftalena",
        "jenis": "Senyawa molekuler",
        "kation": "-",
        "anion": "-",
        "kelarutan": {
            "Air (H2O)": "Tidak larut",
            "Etanol": "Sedikit larut",
            "Aseton": "Larut",
            "n-Heksana": "Larut"
        },
        "keterangan": "Naftalena merupakan senyawa nonpolar yang lebih mudah larut dalam pelarut organik nonpolar."
    },

    "C7H6O2": {
        "nama": "Asam Benzoat",
        "jenis": "Senyawa molekuler",
        "kation": "-",
        "anion": "-",
        "kelarutan": {
            "Air (H2O)": "Sedikit larut",
            "Etanol": "Larut",
            "Aseton": "Larut",
            "n-Heksana": "Data belum tersedia"
        },
        "keterangan": "Asam benzoat memiliki kelarutan terbatas dalam air dan lebih mudah larut dalam beberapa pelarut organik."
    }
}

}


# =====================================
# 3. SIDEBAR
# =====================================

st.sidebar.markdown("# 🧪 SoluCheck")
st.sidebar.markdown("### your little chemistry space ♡")
st.sidebar.markdown("---")

st.sidebar.markdown("### ✨ EXPLORE MENU")

menu = st.sidebar.radio(
    "Pilih halaman:",
    [
        "🏠 Home",
        "🔍 Solubility Checker",
        "📖 Solubility Rules",
        "📚 Compound Library"
    ],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown("🌼 Made for curious minds")
st.sidebar.markdown("♡")


# =====================================
# 4. HALAMAN HOME
# =====================================

if menu == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <h1>☀️ SoluCheck</h1>
        <div class="subtitle">
            Explore Chemical Compounds and Discover Their Solubility
        </div>
        <p>
            SoluCheck membantu kamu mengenali ion
            dan memprediksi kelarutan senyawa kimia! ♡
        </p>
    </div>
    """, unsafe_allow_html=True)

    kolom1, kolom2, kolom3 = st.columns(3)

    with kolom1:
        st.markdown("""
        <div class="card-blue">
            <h2>⚗️</h2>
            <h3>Ion Identification</h3>
            <p>Mengenali kation dan anion pada senyawa.</p>
        </div>
        """, unsafe_allow_html=True)

    with kolom2:
        st.markdown("""
        <div class="card-peach">
            <h2>🧪</h2>
            <h3>Solubility Check</h3>
            <p>Melihat prediksi kelarutan senyawa.</p>
        </div>
        """, unsafe_allow_html=True)

    with kolom3:
        st.markdown("""
        <div class="card-purple">
            <h2>📖</h2>
            <h3>Compound Library</h3>
            <p>Menjelajahi daftar senyawa dan informasinya.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="garden">
        ☁️ &nbsp; 🌼 &nbsp; ☀️ &nbsp; 🌷
        <br><br>
        🌱 🌼 🌿 🌻 🌱 🌷 🌿 🌼
        <p>Chemistry can be fun!</p>
        <p>Learn something new with SoluCheck.</p>
    </div>
    """, unsafe_allow_html=True)


# =====================================
# 5. SOLUBILITY CHECKER
# =====================================

elif menu == "🔍 Solubility Checker":

    st.title("🔍 Solubility Checker")

    st.write(
        "Masukkan rumus kimia senyawa dan pilih pelarut "
        "untuk melihat informasi kelarutannya."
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

            st.markdown("### 🧪 Informasi Senyawa")

            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.write("**Nama senyawa:**", senyawa["nama"])
            st.write("**Rumus kimia:**", rumus)
            st.write("**Jenis senyawa:**", senyawa["jenis"])
            st.markdown("</div>", unsafe_allow_html=True)

            if senyawa["jenis"] == "Senyawa ionik":

                kolom1, kolom2 = st.columns(2)

                with kolom1:
                    st.markdown('<div class="result-box">', unsafe_allow_html=True)
                    st.write("**Kation**")
                    st.subheader(senyawa["kation"])
                    st.markdown("</div>", unsafe_allow_html=True)

                with kolom2:
                    st.markdown('<div class="result-box">', unsafe_allow_html=True)
                    st.write("**Anion**")
                    st.subheader(senyawa["anion"])
                    st.markdown("</div>", unsafe_allow_html=True)

            else:
                st.info("Kation dan anion tidak berlaku untuk senyawa molekuler.")

            st.markdown("---")
            st.subheader("🌼 Hasil Prediksi Kelarutan")

            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.write("**Pelarut:**", pilihan_pelarut)
            st.subheader(hasil)
            st.markdown("</div>", unsafe_allow_html=True)

            if hasil == "Data belum tersedia":
                st.warning("Data kelarutan untuk kombinasi ini belum tersedia.")

            st.write("**Keterangan:**")
            st.write(senyawa["keterangan"])

        else:
            st.error(
                "Senyawa tidak ditemukan. "
                "Silakan periksa kembali rumus kimia."
            )


# =====================================
# 6. SOLUBILITY RULES
# =====================================

elif menu == "📖 Solubility Rules":

    st.title("📖 Solubility Rules")

    st.write(
        "Aturan umum untuk memprediksi kelarutan senyawa ionik dalam air."
    )

    st.markdown("---")

    st.markdown("""
    <div class="card-blue">
        <h3>1. Golongan IA</h3>
        <p>Garam yang mengandung ion golongan IA umumnya larut dalam air.</p>
    </div>

    <div class="card-peach">
        <h3>2. Nitrat (NO3-)</h3>
        <p>Semua garam nitrat umumnya larut dalam air.</p>
    </div>

    <div class="card-purple">
        <h3>3. Klorida (Cl-)</h3>
        <p>Sebagian besar garam klorida larut, kecuali beberapa senyawa seperti AgCl.</p>
    </div>

    <div class="card-blue">
        <h3>4. Sulfat (SO4 2-)</h3>
        <p>Sebagian besar garam sulfat larut, dengan pengecualian seperti BaSO4.</p>
    </div>

    <div class="card-peach">
        <h3>5. Karbonat (CO3 2-)</h3>
        <p>Sebagian besar garam karbonat tidak larut, kecuali garam golongan IA dan NH4+.</p>
    </div>

    <div class="card-purple">
        <h3>6. Hidroksida (OH-)</h3>
        <p>Sebagian besar hidroksida tidak larut, kecuali hidroksida golongan IA.</p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "Catatan: Aturan ini digunakan untuk memprediksi "
        "kelarutan senyawa ionik dalam air."
    )


# =====================================
# 7. COMPOUND LIBRARY
# =====================================

elif menu == "📚 Compound Library":

    st.title("📚 Compound Library")

    st.write(
        "Cari dan pelajari senyawa yang tersedia dalam database SoluCheck."
    )

    st.markdown("---")

    pencarian = st.text_input(
        "Cari senyawa:",
        placeholder="Contoh: Natrium Klorida atau NaCl"
    )

    jumlah = 0

    for rumus in data_senyawa:

        senyawa = data_senyawa[rumus]
        nama = senyawa["nama"]

        if pencarian.lower() in nama.lower() or pencarian.lower() in rumus.lower():

            jumlah = jumlah + 1

            with st.container(border=True):

                st.subheader("🧪 " + nama)

                st.write("**Rumus kimia:**", rumus)
                st.write("**Jenis senyawa:**", senyawa["jenis"])

                st.write(
                    "**Kelarutan dalam air:**",
                    senyawa["kelarutan"]["Air (H2O)"]
                )

                st.write("**Keterangan:**", senyawa["keterangan"])

    if jumlah == 0:
        st.warning("Senyawa tidak ditemukan dalam database.")


# =====================================
# 8. FOOTER
# =====================================

st.markdown("---")

st.markdown("""
<div class="footer">
    🌼 SoluCheck | Your Little Chemistry Space ♡
</div>
""", unsafe_allow_html=True)
