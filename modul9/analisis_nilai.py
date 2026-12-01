# analisis_nilai.py - Tugas 1: Analisis nilai mahasiswa
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Analisis Nilai", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/nilai.csv")
    df["nilai_akhir"] = 0.4 * df["nilai_uts"] + 0.6 * df["nilai_uas"]
    return df


df = muat_data()
st.title("Analisis Nilai Mahasiswa")

# Filter program studi
semua_prodi = sorted(df["prodi"].unique())
prodi = st.sidebar.multiselect("Program studi", semua_prodi, default=semua_prodi)

hasil = df[df["prodi"].isin(prodi)]
if hasil.empty:
    st.warning("Pilih minimal satu program studi.")
    st.stop()

st.write(f"Data terpilih: **{len(hasil)}** dari {len(df)} mahasiswa.")

# KPI
k1, k2, k3 = st.columns(3)
k1.metric("Rata-rata nilai akhir", f"{hasil['nilai_akhir'].mean():.1f}")
k2.metric("Nilai tertinggi", f"{hasil['nilai_akhir'].max():.1f}")
persen = (hasil["nilai_akhir"] >= 60).mean() * 100
k3.metric("Nilai akhir 60 ke atas", f"{persen:.1f}%")

# Grafik batang rata-rata per prodi
st.subheader("Rata-rata Nilai Akhir per Program Studi")
rata_prodi = hasil.groupby("prodi")["nilai_akhir"].mean()
st.bar_chart(rata_prodi)

# Histogram nilai akhir
st.subheader("Histogram Nilai Akhir")
cacah, tepi = np.histogram(hasil["nilai_akhir"], bins=8)
label = [f"{i + 1:02d}: {tepi[i]:.0f}-{tepi[i + 1]:.0f}" for i in range(len(cacah))]
st.bar_chart(pd.DataFrame({"rentang": label, "jumlah": cacah}), x="rentang", y="jumlah")

st.subheader("Data")
st.dataframe(hasil, hide_index=True)