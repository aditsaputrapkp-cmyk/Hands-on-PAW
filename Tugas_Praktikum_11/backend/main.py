"""Tugas Praktikum Minggu 11 - Hands-on P11.

Bagian 1.1: server FastAPI pertama.
Bagian 1.3: CORS untuk halaman KRS di http://localhost:3000.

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


@app.get("/")
def beranda():
    return {"pesan": "Server FastAPI berjalan"}
