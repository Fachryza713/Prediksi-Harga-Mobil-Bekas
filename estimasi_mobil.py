import pickle
import streamlit as st
import os

# Load model yang sudah disimpan
# Mendapatkan path direktori file saat ini
current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, 'estimasi_mobil.sav')
model = pickle.load(open(model_path, 'rb'))

# Judul aplikasi
st.title('Estimasi Harga Mobil Bekas')
st.write('Aplikasi untuk memprediksi harga mobil bekas Toyota berdasarkan fitur-fitur kendaraan.')

st.divider()

# Input dari user
st.subheader('Masukkan Data Mobil:')

col1, col2 = st.columns(2)

with col1:
    year = st.number_input('Year (Tahun Mobil)', min_value=1990, max_value=2025, value=2019)
    mileage = st.number_input('Mileage (Kilometer Tempuh)', min_value=0, max_value=500000, value=15000)
    tax = st.number_input('Tax (Pajak dalam £)', min_value=0, max_value=1000, value=150)

with col2:
    mpg = st.number_input('MPG (Konsumsi BBM)', min_value=0.0, max_value=200.0, value=55.4)
    engineSize = st.number_input('Engine Size (Ukuran Mesin dalam L)', min_value=0.0, max_value=10.0, value=1.8, step=0.1)

st.divider()

# Tombol prediksi
if st.button('🚗 Estimasi Harga', type='primary'):
    # Prediksi menggunakan model
    prediksi = model.predict([[year, mileage, tax, mpg, engineSize]])
    
    # Tampilkan hasil
    st.success(f'### Estimasi Harga Mobil: £{prediksi[0]:,.2f}')
    
    # Informasi tambahan
    st.info(f'''
    **Detail Input:**
    - Tahun: {year}
    - Mileage: {mileage:,} miles
    - Tax: £{tax}
    - MPG: {mpg}
    - Engine Size: {engineSize}L
    ''')

# Footer
st.divider()
st.caption('Dibuat dengan ❤️ menggunakan Streamlit | Model: Linear Regression')
