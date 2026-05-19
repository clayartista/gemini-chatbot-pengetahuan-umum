import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# --- 1. MEMBACA KUNCI RAHASIA DARI FILE .ENV ---
# Memuat file .env yang sudah kita buat
load_dotenv()

# Mengambil API key dari dalam brankas .env
API_KEY = os.getenv("GEMINI_API_KEY")

# Mengecek apakah API key berhasil ditemukan
if not API_KEY:
    st.error("API Key tidak ditemukan! Pastikan file .env sudah dibuat dan isinya benar.")
    st.stop() # Menghentikan aplikasi jika kunci tidak ada

# Menghubungkan ke Google Gemini
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

# --- 2. TAMPILAN HALAMAN WEB ---
st.title("🤖 Chatbot Pengetahuan Umum")
st.write("Halo! Aku adalah asisten pintar. Tanyakan apa saja kepadaku!")

# --- 3. MENYIMPAN RIWAYAT OBROLAN ---
if "pesan_obrolan" not in st.session_state:
    st.session_state.pesan_obrolan = []

# Menampilkan kembali pesan yang sudah diketik sebelumnya
for pesan in st.session_state.pesan_obrolan:
    with st.chat_message(pesan["pengirim"]):
        st.markdown(pesan["isi"])

# --- 4. KOLOM INPUT UNTUK BERTANYA ---
pertanyaan_user = st.chat_input("Ketik pertanyaanmu di sini...")

if pertanyaan_user:
    # Tampilkan pertanyaan user di layar
    with st.chat_message("user"):
        st.markdown(pertanyaan_user)
    
    # Simpan pertanyaan ke dalam riwayat
    st.session_state.pesan_obrolan.append({"pengirim": "user", "isi": pertanyaan_user})

    # --- 5. GEMINI BERPIKIR DAN MENJAWAB ---
    with st.chat_message("assistant"):
        try:
            # Mengirim pertanyaan ke Gemini
            jawaban = model.generate_content(pertanyaan_user)
            
            # Menampilkan jawaban di layar
            st.markdown(jawaban.text)
            
            # Menyimpan jawaban Gemini ke dalam riwayat
            st.session_state.pesan_obrolan.append({"pengirim": "assistant", "isi": jawaban.text})
            
        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")