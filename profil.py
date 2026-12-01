import streamlit as st

st.set_page_config(page_title="Profil Mahasiswa", layout="centered")

st.title("Halaman Profil")

nama = st.text_input("Nama")
nim = st.text_input("NIM")
prodi = st.selectbox("Program Studi", ["Informatika", "Sistem Informasi", "Sains Data"])

st.subheader("Hasil")
col1, col2, col3 = st.columns(3)
col1.metric("Nama", nama if nama else "-")
col2.metric("NIM", nim if nim else "-")
col3.metric("Program Studi", prodi)