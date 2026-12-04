"""Tugas Praktikum Minggu 11 - Hands-on P11.

Bagian 1.1: server FastAPI pertama.
Bagian 1.3: CORS untuk halaman KRS di http://localhost:3000.
Bagian 1.4: endpoint /matkul sederhana agar halaman KRS bisa mengambil data.

Menjalankan:
    pip install -r requirements.txt
    uvicorn main:app --reload
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API Matkul - Tugas Praktikum 11")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data masih disimpan di list Python (belum pakai database).
matkul_db = [
    {"kode": "IF101", "nama": "Pengantar Teknologi Informasi", "sks": 2},
    {"kode": "IF102", "nama": "Algoritma dan Pemrograman", "sks": 4},
    {"kode": "IF201", "nama": "Struktur Data", "sks": 3},
    {"kode": "IF202", "nama": "Basis Data", "sks": 3},
    {"kode": "IF301", "nama": "Pemrograman Web", "sks": 3},
    {"kode": "IF302", "nama": "Rekayasa Perangkat Lunak", "sks": 3},
]


@app.get("/")
def beranda():
    return {"pesan": "Server FastAPI berjalan"}


@app.get("/matkul")
def daftar_matkul():
    return matkul_db
