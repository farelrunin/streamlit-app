import streamlit as st
import math  

def kalkulator():
    st.header("🧮 Kalkulator Sederhana")

    angka1 = st.number_input("Masukkan angka pertama:", value=0, step=1, format="%d")
    angka2 = st.number_input("Masukkan angka kedua:", value=0, step=1, format="%d")

    operator = st.selectbox("Pilih operator:", ["+", "-", "×", "÷", "^", "√"])

    if st.button("Hitung"):
        hasil = None
        if operator == "+":
            hasil = angka1 + angka2
        elif operator == "-":
            hasil = angka1 - angka2
        elif operator == "×":
            hasil = angka1 * angka2
        elif operator == "÷":
            if angka2 != 0:
                hasil = angka1 / angka2
            else:
                hasil = "Error: Pembagian dengan nol tidak diperbolehkan."
        elif operator == "^": 
            hasil = angka1 ** angka2
        elif operator == "√":  
            if angka1 >= 0:
                hasil = math.sqrt(angka1)
                st.info("Catatan: Akar kuadrat menggunakan angka pertama")
            else:
                hasil = "Error: Tidak bisa menghitung akar dari bilangan negatif."

        if isinstance(hasil, float) and isinstance(hasil, (int, float)) and not isinstance(hasil, str):
            if hasil.is_integer():
                hasil = int(hasil)
        st.success(f"Hasil: {hasil}")

def konversi_suhu():
    st.header("🌡️ Konversi Suhu")

    nilai = st.number_input("Masukkan nilai suhu:", value=0, step=1, format="%d")

    asal = st.selectbox("Dari satuan:", ["Celcius", "Reamur", "Fahrenheit"])
    tujuan = st.selectbox("Ke satuan:", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi"):
        hasil = None

        if asal == "Celcius":
            if tujuan == "Celcius":
                hasil = nilai
            elif tujuan == "Reamur":
                hasil = (4/5) * nilai
            elif tujuan == "Fahrenheit":
                hasil = (9/5) * nilai + 32

        elif asal == "Reamur":
            if tujuan == "Celcius":
                hasil = (5/4) * nilai
            elif tujuan == "Reamur":
                hasil = nilai
            elif tujuan == "Fahrenheit":
                hasil = (9/4) * nilai + 32

        elif asal == "Fahrenheit":
            if tujuan == "Celcius":
                hasil = (5/9) * (nilai - 32)
            elif tujuan == "Reamur":
                hasil = (4/9) * (nilai - 32)
            elif tujuan == "Fahrenheit":
                hasil = nilai

        if isinstance(hasil, float) and hasil.is_integer():
            hasil = int(hasil)
        st.success(f"Hasil konversi: {hasil} {tujuan}")

def fibonacci():
    st.header("🔢 Deret Fibonacci")

    n = st.number_input("Masukkan jumlah bilangan (n):", min_value=1, value=5, step=1, format="%d")

    if st.button("Generate"):
        deret = []
        a, b = 0, 1
        for _ in range(int(n)):
            deret.append(a)
            a, b = b, a + b

        st.write(f"Deret Fibonacci hingga {n} bilangan:")
        st.success(", ".join(map(str, deret)))

def main():
    st.title("✨ Aplikasi Multi-Fitur dengan Streamlit")
    st.sidebar.title("📌 Menu Navigasi")

    menu = st.sidebar.radio("Pilih fitur:", ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

    if menu == "Kalkulator":
        kalkulator()
    elif menu == "Konversi Suhu":
        konversi_suhu()
    elif menu == "Deret Fibonacci":
        fibonacci()


if __name__ == "__main__":
    main()
