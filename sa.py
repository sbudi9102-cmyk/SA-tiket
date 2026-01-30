import streamlit as st
from datetime import date
import urllib.parse

# ================== KONFIGURASI HALAMAN ==================
st.set_page_config(
    page_title="Pemesanan Tiket Bus",
    page_icon="🚌",
    layout="centered"
)

st.title("🚌 Pemesanan Tiket Bus")
st.subheader("Agen Bus Sumber Arta – Kali Malang")
st.write("---")

# ================== DATA TUJUAN ==================
tujuan_list = [
    "Cirebon / Brebes / Tegal / Pemalang / Slawi / Pekalongan",
    "Pemalang / Randudongkal / Belik / Purbalingga / Wonosobo",
    "Semarang / Pati / Kudus",
    "Solo / Wonogiri / Purwantoro / Pacitan / Manyaran / Pracimantoro",
    "Klaten / Jogja",
    "Sragen / Ngawi / Purwodadi",
    "Magelang / Muntilan / Jogja"
]

# ================== BUS BERDASARKAN WAKTU ==================
bus_by_waktu = {
    "Pagi": [
        "Bus Sedya Mulya",
        "Bus 168 Trans",
        "Bus Gunung Harta",
        "Bus Handoyo",
        "Bus Garuda Mas"
    ],
    "Siang": [
        "Bus Handoyo",
        "Bus Garuda Mas"
    ],
    "Malam": [
        "Bus Sedya Mulya",
        "Bus Dedy Jaya",
        "Bus Garuda Mas",
        "Bus Handoyo",
        "Bus 168 Trans",
        "Bus Barxolid"
    ]
}

# ================== VALIDASI BUS & TUJUAN ==================
bus_tujuan = {
    "Bus Sedya Mulya": [
        "Solo / Wonogiri / Purwantoro / Pacitan / Manyaran / Pracimantoro"
    ],
    "Bus 168 Trans": [
        "Pemalang / Randudongkal / Belik / Purbalingga / Wonosobo"
    ],
    "Bus Gunung Harta": [
        "Klaten / Jogja"
    ],
    "Bus Handoyo": [
        "Magelang / Muntilan / Jogja",
        "Klaten / Jogja"
    ],
    "Bus Garuda Mas": [
        "Sragen / Ngawi / Purwodadi"
    ],
    "Bus Dedy Jaya": [
        "Cirebon / Brebes / Tegal / Pemalang / Slawi / Pekalongan"
    ],
    "Bus Barxolid": [
        "Semarang / Pati / Kudus"
    ]
}

# ================== KONFIGURASI WHATSAPP ==================
WA_AGEN = "6288809339268"

# ================== HARI INDONESIA ==================
hari_id = {
    0: "Senin",
    1: "Selasa",
    2: "Rabu",
    3: "Kamis",
    4: "Jumat",
    5: "Sabtu",
    6: "Minggu"
}

# ================== FORM PEMESANAN ==================
with st.form("form_tiket"):
    nama = st.text_input("Nama Pemesan", placeholder="Masukkan nama lengkap")
    no_hp = st.text_input("Nomor Telepon Pemesan", placeholder="08xxxxxxxxxx")

    asal = st.selectbox(
        "Kota Asal",
        ["Agen Bus Sumber Arta – Kali Malang"]
    )

    tujuan = st.selectbox(
        "Tujuan Perjalanan",
        tujuan_list
    )

    waktu = st.selectbox(
        "Waktu Keberangkatan",
        ["Pagi", "Siang", "Malam"]
    )

    bus = st.selectbox(
        "Pilih Bus",
        bus_by_waktu[waktu]
    )

    tanggal = st.date_input(
        "Tanggal Berangkat",
        min_value=date.today()
    )

    jumlah = st.number_input(
        "Jumlah Penumpang",
        min_value=1,
        max_value=10,
        step=1
    )

    submit = st.form_submit_button("🎟️ Pesan Tiket")

# ================== PROSES PEMESANAN ==================
if submit:
    if nama.strip() == "" or no_hp.strip() == "":
        st.error("❌ Nama dan Nomor Telepon wajib diisi")

    elif tujuan not in bus_tujuan.get(bus, []):
        st.error(
            f"❌ {bus} tidak melayani tujuan:\n{tujuan}\n\n"
            "Silakan pilih bus atau tujuan yang sesuai."
        )

    else:
        hari = hari_id[tanggal.weekday()]
        tanggal_format = tanggal.strftime("%d-%m-%Y")

        st.success("✅ Pemesanan berhasil! Anda akan diarahkan ke WhatsApp agen.")

        ringkasan = f"""
PEMESANAN TIKET BUS

Nama Pemesan : {nama}
No. HP       : {no_hp}
Asal         : {asal}
Tujuan       : {tujuan}
Keberangkatan: {waktu}
Bus          : {bus}
Hari         : {hari}
Tanggal      : {tanggal_format}
Penumpang    : {jumlah}

Mohon konfirmasi ketersediaan & pembayaran.
Terima kasih.
"""

        pesan_wa = urllib.parse.quote(ringkasan)
        wa_link = f"https://wa.me/{WA_AGEN}?text={pesan_wa}"

        st.markdown(
            f"""
            <meta http-equiv="refresh" content="3;url={wa_link}">
            <a href="{wa_link}" target="_blank">
            👉 Klik di sini jika tidak otomatis dialihkan ke WhatsApp
            </a>
            """,
            unsafe_allow_html=True
        )

st.write("---")
st.caption("© Agen Bus Sumber Arta – Kali Malang")
