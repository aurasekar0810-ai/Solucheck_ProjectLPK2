import streamlit as st

st.set_page_config(page_title="SoluCheck", page_icon="🧪")

# JUDUL APLIKASI
st.title("🧪 SoluCheck")
st.write("Website Identifikasi Ion dan Prediksi Kelarutan Senyawa")
st.write("SoluCheck membantu pengguna mengenali senyawa dan mengetahui sifat kelarutannya dalam beberapa pelarut.")

# PILIHAN PELARUT
pelarut = ["Air (H2O)", "Etanol", "Aseton", "n-Heksana"]

# DATA SENYAWA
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
        "keterangan": "NaCl merupakan senyawa ionik yang mudah larut dalam air."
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
        "keterangan": "Semua garam nitrat pada umumnya larut dalam air."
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
        "keterangan": "AgCl merupakan pengecualian dari aturan umum garam klorida."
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
        "keterangan": "BaSO4 termasuk pengecualian garam sulfat yang sukar larut."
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
        "keterangan": "NaOH merupakan basa kuat yang mudah larut dalam air."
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
        "keterangan": "Ca(OH)2 memiliki kelarutan yang terbatas dalam air."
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
        "keterangan": "CuSO4 merupakan garam sulfat yang larut dalam air."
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
        "keterangan": "Garam yang mengandung ion logam alkali pada umumnya larut dalam air."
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
        "keterangan": "Iodin merupakan senyawa nonpolar yang lebih mudah larut dalam pelarut organik tertentu."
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
        "keterangan": "Sukrosa memiliki banyak gugus hidroksil sehingga mudah berinteraksi dengan air."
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
        "keterangan": "Glukosa memiliki banyak gugus hidroksil yang dapat membentuk ikatan hidrogen dengan air."
    }
}


# MENU APLIKASI
menu = st.sidebar.radio(
    "Pilih Menu",
    ["Home", "Solubility Checker", "Solubility Rules", "Compound Library"]
)


# MENU HOME
if menu == "Home":
    st.header("Selamat Datang di SoluCheck!")
    st.write("SoluCheck merupakan aplikasi sederhana untuk membantu mempelajari identifikasi ion dan kelarutan senyawa.")
    st.subheader("Fitur Aplikasi")
    st.write("1. Solubility Checker: mencari informasi kelarutan senyawa.")
    st.write("2. Solubility Rules: melihat aturan umum kelarutan senyawa ionik dalam air.")
    st.write("3. Compound Library: melihat daftar senyawa yang tersedia.")


# MENU SOLUBILITY CHECKER
elif menu == "Solubility Checker":
    st.header("Solubility Checker")

    rumus = st.text_input("Masukkan rumus kimia senyawa:")

    pilihan_pelarut = st.selectbox("Pilih pelarut:", pelarut)

    if st.button("Cek Kelarutan"):

        # Mengubah angka subskrip menjadi angka biasa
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

            st.success("Senyawa ditemukan!")

            st.write("Nama senyawa:", senyawa["nama"])
            st.write("Jenis senyawa:", senyawa["jenis"])

            if senyawa["jenis"] == "Senyawa ionik":
                st.write("Kation:", senyawa["kation"])
                st.write("Anion:", senyawa["anion"])
            else:
                st.write("Kation dan anion: Tidak berlaku untuk senyawa ini.")

            st.subheader("Hasil Prediksi Kelarutan")

            hasil = senyawa["kelarutan"][pilihan_pelarut]

            if hasil == "Data belum tersedia":
                st.warning("Data kelarutan untuk pelarut ini belum tersedia.")
            else:
                st.info("Kelarutan dalam " + pilihan_pelarut + ": " + hasil)

            st.write("Keterangan:", senyawa["keterangan"])

        else:
            st.error("Senyawa tidak ditemukan dalam database.")


# MENU SOLUBILITY RULES
elif menu == "Solubility Rules":
    st.header("Solubility Rules")
    st.write("Berikut merupakan aturan umum kelarutan senyawa ionik dalam air.")

    st.subheader("Aturan Umum")
    st.write("1. Semua garam yang mengandung ion golongan IA umumnya larut.")
    st.write("2. Semua garam nitrat (NO3-) umumnya larut.")
    st.write("3. Sebagian besar garam klorida (Cl-) larut, kecuali beberapa senyawa seperti AgCl.")
    st.write("4. Sebagian besar garam sulfat (SO4 2-) larut, kecuali BaSO4 dan beberapa senyawa lainnya.")
    st.write("5. Sebagian besar garam karbonat (CO3 2-) tidak larut, kecuali garam dari golongan IA dan NH4+.")
    st.write("6. Sebagian besar hidroksida (OH-) tidak larut, kecuali hidroksida golongan IA.")

    st.warning("Aturan ini digunakan untuk memprediksi kelarutan dalam air, bukan untuk semua jenis pelarut.")


# MENU COMPOUND LIBRARY
elif menu == "Compound Library":
    st.header("Compound Library")

    pencarian = st.text_input("Cari nama atau rumus senyawa:")

    for rumus in data_senyawa:
        nama = data_senyawa[rumus]["nama"]

        if pencarian.lower() in nama.lower() or pencarian.lower() in rumus.lower():
            st.write("**" + nama + " (" + rumus + ")**")
            st.write("Jenis:", data_senyawa[rumus]["jenis"])
            st.write("Kelarutan dalam air:", data_senyawa[rumus]["kelarutan"]["Air (H2O)"])
            st.write("---")
