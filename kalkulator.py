import streamlit as st

st.set_page_config(page_title="Kalkulator Sederhana", layout="centered")

st.title("Kalkulator Sederhana")

a = st.number_input("Angka pertama", value=0.0)
b = st.number_input("Angka kedua", value=0.0)
operasi = st.selectbox("Operasi", ["+", "-", "x", ":", "pangkat"])

if st.button("Hitung"):
    if operasi == "+":
        hasil = a + b
    elif operasi == "-":
        hasil = a - b
    elif operasi == "x":
        hasil = a * b
    elif operasi == ":":
        if b == 0:
            st.error("Error: pembagian dengan nol tidak diperbolehkan!")
            st.stop()
        hasil = a / b
    else:
        hasil = a ** b

    st.success(f"Hasil: {a} {operasi} {b} = {hasil}")