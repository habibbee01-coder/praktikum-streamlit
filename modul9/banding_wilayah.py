# banding_wilayah.py - Tugas Mandiri Praktikum 9
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Perbandingan Wilayah", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


df = muat_data()
st.title("Perbandingan Omzet Antar Wilayah")

daftar_wilayah = sorted(df["wilayah"].unique())
kol_a, kol_b = st.columns(2)
wilayah_1 = kol_a.selectbox("Wilayah 1", daftar_wilayah, index=0)
wilayah_2 = kol_b.selectbox(
    "Wilayah 2", daftar_wilayah, index=min(1, len(daftar_wilayah) - 1)
)

omzet_1 = df[df["wilayah"] == wilayah_1]["total"].sum()
omzet_2 = df[df["wilayah"] == wilayah_2]["total"].sum()
selisih = omzet_1 - omzet_2

k1, k2, k3 = st.columns(3)
k1.metric(f"Omzet {wilayah_1}", rupiah(omzet_1))
k2.metric(f"Omzet {wilayah_2}", rupiah(omzet_2))
k3.metric(f"Selisih ({wilayah_1} - {wilayah_2})", rupiah(selisih))

# Grafik garis omzet bulanan dua wilayah dalam satu grafik
st.subheader("Tren Omzet Bulanan")
sub = df[df["wilayah"].isin([wilayah_1, wilayah_2])].set_index("tanggal")
tren = (
    sub.groupby("wilayah")["total"]
    .resample("MS")
    .sum()
    .unstack(0)
    .fillna(0)
)
tren.index = tren.index.strftime("%Y-%m")
st.line_chart(tren)