"""Tugas Praktikum Minggu 11 - Hands-on P11.

Bagian 1.1: server FastAPI pertama.

Menjalankan:
    pip install -r requirements.txt
    uvicorn main:app --reload
"""

from fastapi import FastAPI

app = FastAPI(title="API Matkul - Tugas Praktikum 11")


@app.get("/")
def beranda():
    return {"pesan": "Server FastAPI berjalan"}
