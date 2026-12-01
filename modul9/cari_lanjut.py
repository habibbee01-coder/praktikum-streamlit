# cari_lanjut.py - Tugas Mandiri Praktikum 9
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pencarian Lanjutan", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()
st.title("Pencarian Lanjutan Data Penjualan")

kata_raw = st.text_input(
    "Kata kunci (pisahkan dengan koma, cocok jika salah satu ada)",
    placeholder="mis. buku, mouse, surabaya",
)
pilihan_kolom = ["Semua kolom teks", "produk", "kategori", "wilayah"]
kolom_pilih = st.selectbox("Cari pada kolom", pilihan_kolom)

min_harga = int(df["harga_satuan"].min())
max_harga = int(df["harga_satuan"].max())
rentang_harga = st.slider(
    "Rentang harga satuan (Rp)",
    min_value=min_harga,
    max_value=max_harga,
    value=(min_harga, max_harga),
    step=5000,
)

# Filter rentang harga terlebih dahulu
hasil = df[df["harga_satuan"].between(rentang_harga[0], rentang_harga[1])]

# Filter multi-kata kunci bila diisi
daftar_kata = [k.strip().lower() for k in kata_raw.split(",") if k.strip()]
if daftar_kata:
    kolom_teks = ["produk", "kategori", "wilayah"]
    daftar_kol = kolom_teks if kolom_pilih == "Semua kolom teks" else [kolom_pilih]

    cocok_gabungan = pd.Series(False, index=hasil.index)
    for kunci in daftar_kata:
        cocok_kunci = hasil[daftar_kol].apply(
            lambda s: s.str.contains(kunci, case=False, na=False, regex=False)
        ).any(axis=1)
        cocok_gabungan = cocok_gabungan | cocok_kunci

    hasil = hasil[cocok_gabungan]

st.write(f"Jumlah hasil ditemukan: **{len(hasil)}** baris.")

if hasil.empty:
    st.warning("Tidak ada data yang sesuai dengan kata kunci dan rentang harga.")
    st.stop()

st.dataframe(hasil, hide_index=True)
st.download_button(
    label="Unduh hasil pencarian (CSV)",
    data=hasil.to_csv(index=False).encode("utf-8"),
    file_name="hasil_pencarian_lanjutan.csv",
    mime="text/csv",
)