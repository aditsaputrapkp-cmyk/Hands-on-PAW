"""Tugas Praktikum Minggu 11 - Hands-on P11.

Bagian 1.1: server FastAPI pertama.
Bagian 1.3: CORS untuk halaman KRS di http://localhost:3000.
Bagian 1.4: endpoint /matkul sederhana agar halaman KRS bisa mengambil data.

Menjalankan:
    pip install -r requirements.txt
    uvicorn main:app --reload
"""

from fastapi import FastAPI, HTTPException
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
    {"kode": "IF25-12003", "nama": "Algoritma dan Struktur Data", "sks": 4},
    {"kode": "IF25-21011", "nama": "Dasar Rekayasa Perangkat Lunak", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21009", "nama": "Pemrograman Berorientasi Objek", "sks": 3},
    {"kode": "IF1222", "nama": "Algoritma dan Pemrograman II", "sks": 3},
    {"kode": "IF25-21013", "nama": "Strategi Algoritma", "sks": 3},
]


@app.get("/")
def beranda():
    return {"pesan": "Server FastAPI berjalan"}


# A = digit terakhir NIM (NIM berakhiran 8), batas bawaan = 5 + A.
A = 8
BATAS_BAWAAN = 5 + A


@app.get("/matkul")
def daftar_matkul(sks: int | None = None, limit: int = BATAS_BAWAAN):
    """Daftar matkul, bisa disaring berdasarkan jumlah SKS.

    - `sks` opsional: kalau diisi, hanya matkul dengan SKS tersebut yang dikembalikan.
    - `limit` opsional: jumlah maksimal data, bawaannya 5 + A = 13.
    """
    hasil = matkul_db
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:limit]


@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    """Ambil satu matkul berdasarkan kode.

    Kalau kodenya tidak ada di data, balas 404.
    """
    for m in matkul_db:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail=f"Matkul dengan kode {kode} tidak ditemukan")
