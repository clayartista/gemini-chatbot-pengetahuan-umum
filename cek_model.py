import google.generativeai as genai
import os
from dotenv import load_dotenv

# Membaca kunci rahasia dari file .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

print("🔍 Mencari daftar model yang bisa digunakan...")
print("==============================================")

# Meminta daftar model ke Google
for model in genai.list_models():
    # Menyaring hanya model yang bisa digunakan untuk tanya-jawab (generateContent)
    if 'generateContent' in model.supported_generation_methods:
        # Menghapus tulisan 'models/' di depan nama agar lebih mudah dibaca
        nama_bersih = model.name.replace('models/', '')
        print("-", nama_bersih)

print("==============================================")
print("Selesai! Silakan pilih salah satu nama di atas.")