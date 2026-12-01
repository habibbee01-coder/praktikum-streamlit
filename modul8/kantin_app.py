# kantin_app.py - Aplikasi Kasir Kantin Kampus
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Kasir Kantin Kampus", layout="centered")

# Daftar menu dan harga
MENU_HARGA = {
    "Nasi Goreng": 15000,
    "Mie Ayam": 12000,
    "Ayam Geprek": 14000,
    "Es Teh Manis": 4000,
    "Kopi Susu": 8000,
}
BIAYA_BUNGKUS = 2000

# Penyimpanan transaksi pada session_state
if "pesanan" not in st.session_state:
    st.session_state.pesanan = []

# Sidebar: data kasir dan reset transaksi
with st.sidebar:
    st.header("Panel Kasir")
    nama_kasir = st.text_input("Nama Kasir yang Bertugas")
    shift = st.selectbox("Shift Kerja", ["Pagi", "Siang"])
    st.divider()
    if st.button("Reset Semua Transaksi"):
        st.session_state.pesanan = []
        st.rerun()

# Judul dan informasi
st.title("Kasir Kantin Kampus")
st.caption("Aplikasi pemesanan makanan dan minuman sederhana")

if nama_kasir.strip():
    st.info(f"Kasir bertugas: **{nama_kasir.strip()}** | Shift: **{shift}**")
else:
    st.warning("Isi nama kasir pada sidebar terlebih dahulu.")

# Formulir pemesanan
st.subheader("Form Pemesanan")
with st.form(key="form_pesanan", clear_on_submit=True):
    nama_pemesan = st.text_input("Nama Pemesan")
    menu = st.selectbox(
        "Pilih Menu",
        list(MENU_HARGA.keys()),
        format_func=lambda m: f"{m} - Rp {MENU_HARGA[m]:,}",
    )
    jumlah = st.number_input("Jumlah Porsi", min_value=1, max_value=20, value=1, step=1)
    bungkus = st.checkbox(f"Bungkus / Take-away (+Rp {BIAYA_BUNGKUS:,})")
    tambah = st.form_submit_button("Tambah Pesanan", type="primary")

# Validasi dan penyimpanan pesanan
if tambah:
    if nama_pemesan.strip() == "":
        st.error("Gagal: Nama pemesan tidak boleh kosong!")
    else:
        total = MENU_HARGA[menu] * jumlah + (BIAYA_BUNGKUS if bungkus else 0)
        st.session_state.pesanan.append({
            "Pemesan": nama_pemesan.strip(),
            "Menu": menu,
            "Jumlah": jumlah,
            "Bungkus": "Ya" if bungkus else "Tidak",
            "Total (Rp)": total,
        })
        st.success(f"Pesanan atas nama **{nama_pemesan.strip()}** berhasil ditambahkan!")

# Rekap pesanan dan total pendapatan
st.divider()
st.subheader("Rekap Pesanan")
if st.session_state.pesanan:
    df = pd.DataFrame(st.session_state.pesanan)
    st.dataframe(df, width="stretch")
    total_pendapatan = int(df["Total (Rp)"].sum())
    st.subheader(f"Total Pendapatan Shift {shift}: Rp {total_pendapatan:,}")
else:
    st.info("Belum ada pesanan.")