# =====================================
# SOLUCHECK - DATABASE SENYAWA
# =====================================

senyawa = {
    "NaCl": {
        "nama": "Natrium klorida",
        "kation": "Na⁺ (Natrium)",
        "anion": "Cl⁻ (Klorida)",
        "kategori": "Larut",
        "aturan": "Sebagian besar garam klorida larut dalam air. NaCl termasuk senyawa yang mudah larut.",
        "contoh": ["KCl", "NH₄Cl", "NaBr"]
    },
    "KNO3": {
        "nama": "Kalium nitrat",
        "kation": "K⁺ (Kalium)",
        "anion": "NO₃⁻ (Nitrat)",
        "kategori": "Larut",
        "aturan": "Semua garam nitrat umumnya larut dalam air.",
        "contoh": ["NaNO₃", "AgNO₃", "Ca(NO₃)₂"]
    },
    "AgCl": {
        "nama": "Perak klorida",
        "kation": "Ag⁺ (Perak)",
        "anion": "Cl⁻ (Klorida)",
        "kategori": "Sukar larut",
        "aturan": "Sebagian besar klorida larut, tetapi AgCl merupakan salah satu pengecualiannya.",
        "contoh": ["PbCl₂", "Hg₂Cl₂"]
    },
    "BaSO4": {
        "nama": "Barium sulfat",
        "kation": "Ba²⁺ (Barium)",
        "anion": "SO₄²⁻ (Sulfat)",
        "kategori": "Sukar larut",
        "aturan": "Sebagian besar sulfat larut, tetapi BaSO₄ termasuk pengecualian.",
        "contoh": ["PbSO₄", "SrSO₄"]
    },
    "CaCO3": {
        "nama": "Kalsium karbonat",
        "kation": "Ca²⁺ (Kalsium)",
        "anion": "CO₃²⁻ (Karbonat)",
        "kategori": "Sukar larut",
        "aturan": "Sebagian besar garam karbonat sukar larut, kecuali garam dari logam alkali dan amonium.",
        "contoh": ["MgCO₃", "BaCO₃"]
    },
    "Na2CO3": {
        "nama": "Natrium karbonat",
        "kation": "Na⁺ (Natrium)",
        "anion": "CO₃²⁻ (Karbonat)",
        "kategori": "Larut",
        "aturan": "Garam karbonat umumnya sukar larut, tetapi garam logam alkali seperti natrium karbonat larut.",
        "contoh": ["K₂CO₃", "(NH₄)₂CO₃"]
    },
    "NH4Cl": {
        "nama": "Amonium klorida",
        "kation": "NH₄⁺ (Amonium)",
        "anion": "Cl⁻ (Klorida)",
        "kategori": "Larut",
        "aturan": "Sebagian besar garam amonium dan klorida larut dalam air.",
        "contoh": ["NH₄NO₃", "NH₄Br"]
    },
    "PbI2": {
        "nama": "Timbal(II) iodida",
        "kation": "Pb²⁺ (Timbal)",
        "anion": "I⁻ (Iodida)",
        "kategori": "Sukar larut",
        "aturan": "Sebagian besar iodida larut, tetapi PbI₂ termasuk pengecualian.",
        "contoh": ["AgI", "Hg₂I₂"]
    },
    "Mg(OH)2": {
        "nama": "Magnesium hidroksida",
        "kation": "Mg²⁺ (Magnesium)",
        "anion": "OH⁻ (Hidroksida)",
        "kategori": "Sukar larut",
        "aturan": "Sebagian besar hidroksida sukar larut dalam air. Mg(OH)₂ termasuk senyawa yang sukar larut.",
        "contoh": ["Al(OH)₃", "Fe(OH)₃"]
    },
    "NaOH": {
        "nama": "Natrium hidroksida",
        "kation": "Na⁺ (Natrium)",
        "anion": "OH⁻ (Hidroksida)",
        "kategori": "Larut",
        "aturan": "Hidroksida logam alkali seperti NaOH larut dalam air.",
        "contoh": ["KOH", "LiOH"]
    },
    "Ca(OH)2": {
        "nama": "Kalsium hidroksida",
        "kation": "Ca²⁺ (Kalsium)",
        "anion": "OH⁻ (Hidroksida)",
        "kategori": "Sedikit larut",
        "aturan": "Sebagian besar hidroksida sukar larut. Ca(OH)₂ memiliki kelarutan terbatas dalam air.",
        "contoh": ["Sr(OH)₂", "Ba(OH)₂"]
    },
    "CuSO4": {
        "nama": "Tembaga(II) sulfat",
        "kation": "Cu²⁺ (Tembaga)",
        "anion": "SO₄²⁻ (Sulfat)",
        "kategori": "Larut",
        "aturan": "Sebagian besar garam sulfat larut. CuSO₄ termasuk garam sulfat yang larut.",
        "contoh": ["Na₂SO₄", "MgSO₄"]
    },
    "FeCl3": {
        "nama": "Besi(III) klorida",
        "kation": "Fe³⁺ (Besi)",
        "anion": "Cl⁻ (Klorida)",
        "kategori": "Larut",
        "aturan": "Sebagian besar garam klorida larut dalam air. FeCl₃ termasuk senyawa yang larut.",
        "contoh": ["AlCl₃", "CaCl₂"]
    },
    "CH3COONa": {
        "nama": "Natrium asetat",
        "kation": "Na⁺ (Natrium)",
        "anion": "CH₃COO⁻ (Asetat)",
        "kategori": "Larut",
        "aturan": "Garam asetat umumnya larut dalam air.",
        "contoh": ["CH₃COOK", "CH₃COONH₄"]
    },
    "KI": {
        "nama": "Kalium iodida",
        "kation": "K⁺ (Kalium)",
        "anion": "I⁻ (Iodida)",
        "kategori": "Larut",
        "aturan": "Sebagian besar garam iodida larut. Pengecualian tertentu antara lain garam perak dan timbal.",
        "contoh": ["NaI", "LiI"]
    }
}

# =====================================
# FUNGSI PROGRAM
# =====================================

def normalisasi_rumus(rumus):
    """Menghilangkan spasi dan mengubah subskrip menjadi angka biasa."""
    subskrip = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
    return rumus.strip().translate(subskrip)


def cek_kelarutan(rumus):
    return senyawa.get(rumus)


def tampilkan_hasil(rumus):
    hasil = cek_kelarutan(rumus)

    if hasil is not None:
        st.success("Senyawa ditemukan dalam database!")

        st.subheader(hasil["nama"])

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Kation", hasil["kation"])
        with col2:
            st.metric("Anion", hasil["anion"])

        st.markdown("### Hasil Prediksi")
        if hasil["kategori"] == "Larut":
            st.success("Kategori: " + hasil["kategori"])
        elif hasil["kategori"] == "Sedikit larut":
            st.warning("Kategori: " + hasil["kategori"])
        else:
            st.error("Kategori: " + hasil["kategori"])

        st.markdown("### Penjelasan Aturan Kelarutan")
        st.write(hasil["aturan"])

        st.markdown("### Contoh Senyawa Serupa")
        for contoh in hasil["contoh"]:
            st.write("- " + contoh)

    else:
        st.warning("Data senyawa belum tersedia.")
        st.info(
            "Silakan masukkan rumus kimia yang tersedia dalam database "
            "atau hubungi pengelola untuk penambahan data."
        )


# =====================================
# TAMPILAN WEBSITE
# =====================================

import streamlit as st

st.set_page_config(
    page_title="SoluCheck",
    page_icon="🧪",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
h1, h2, h3 {
    color: #17365d;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🧪 SoluCheck")
st.sidebar.caption("Understand Solubility, Simplify Chemistry")

menu = st.sidebar.radio(
    "Menu Navigasi",
    ["Home", "Solubility Checker", "Solubility Rules", "Compound Library"]
)

# =====================================
# HOME
# =====================================

if menu == "Home":

    st.title("🧪 Welcome to SoluCheck!")
    st.subheader("Understand Solubility, Simplify Chemistry")

    st.write(
        "SoluCheck merupakan website edukasi kimia yang membantu "
        "pengguna mengenali ion dan memprediksi kelarutan senyawa "
        "ionik berdasarkan aturan kelarutan dalam air."
    )

    st.info(
        "Masukkan rumus kimia senyawa untuk mengetahui "
        "identitas ion dan kategori kelarutannya."
    )

    st.markdown("### Apa yang bisa dilakukan di SoluCheck?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔍")
        st.write("Identifikasi ion")
        st.caption("Mengenali kation dan anion senyawa.")

    with col2:
        st.markdown("### 💧")
        st.write("Prediksi kelarutan")
        st.caption("Mengetahui kategori kelarutan senyawa.")

    with col3:
        st.markdown("### 📚")
        st.write("Belajar aturan")
        st.caption("Memahami dasar aturan kelarutan.")


# =====================================
# SOLUBILITY CHECKER
# =====================================

elif menu == "Solubility Checker":

    st.title("🔍 Solubility Checker")
    st.write("Periksa karakteristik kelarutan senyawa ionik dalam air.")

    rumus = st.text_input(
        "Masukkan rumus kimia senyawa",
        placeholder="Contoh: NaCl, AgCl, KNO3"
    )

    pelarut = st.selectbox(
        "Pilih jenis pelarut",
        ["Air (H₂O)"]
    )

    if st.button("Cek Kelarutan", type="primary"):
        if rumus.strip() == "":
            st.warning("Silakan masukkan rumus kimia terlebih dahulu.")
        else:
            rumus_bersih = normalisasi_rumus(rumus)
            tampilkan_hasil(rumus_bersih)

    st.caption(
        "Catatan: Prediksi menggunakan database dan aturan kelarutan "
        "senyawa dalam air, bukan pengukuran kelarutan secara kuantitatif."
    )


# =====================================
# SOLUBILITY RULES
# =====================================

elif menu == "Solubility Rules":

    st.title("📚 Solubility Rules")
    st.write("Beberapa aturan umum kelarutan senyawa ionik dalam air.")

    aturan = {
        "Nitrat (NO₃⁻)": "Garam nitrat umumnya larut dalam air.",
        "Asetat (CH₃COO⁻)": "Garam asetat umumnya larut dalam air.",
        "Klorida (Cl⁻)": "Umumnya larut, dengan beberapa pengecualian seperti AgCl dan PbCl₂.",
        "Sulfat (SO₄²⁻)": "Umumnya larut, dengan pengecualian seperti BaSO₄ dan PbSO₄.",
        "Karbonat (CO₃²⁻)": "Umumnya sukar larut, kecuali garam logam alkali dan amonium.",
        "Hidroksida (OH⁻)": "Umumnya sukar larut, kecuali beberapa hidroksida seperti NaOH dan KOH.",
        "Iodida (I⁻)": "Umumnya larut, dengan pengecualian seperti AgI dan PbI₂."
    }

    for ion, penjelasan in aturan.items():
        with st.expander(ion):
            st.write(penjelasan)


# =====================================
# COMPOUND LIBRARY
# =====================================

elif menu == "Compound Library":

    st.title("📖 Compound Library")
    st.write("Daftar senyawa yang tersedia dalam database SoluCheck.")

    for rumus, data in senyawa.items():
        with st.expander(rumus + " - " + data["nama"]):
            st.write("Kation:", data["kation"])
            st.write("Anion:", data["anion"])
            st.write("Kategori kelarutan:", data["kategori"])
            st.write("Aturan:", data["aturan"])
            st.write("Contoh serupa:", ", ".join(data["contoh"]))

    st.caption("Jumlah senyawa dalam database: " + str(len(senyawa)))
