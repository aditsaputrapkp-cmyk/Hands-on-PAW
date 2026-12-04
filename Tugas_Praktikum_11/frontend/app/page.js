"use client";

import { useEffect, useState } from "react";

export default function HalamanKRS() {
  const [data, setData] = useState(null);
  const [galat, setGalat] = useState(null);

  useEffect(() => {
    fetch("http://localhost:8000/matkul")
      .then((r) => r.json())
      .then(setData)
      .catch(setGalat);
    // TypeError: Failed to fetch  -> muncul saat CORS belum dipasang
  }, []);

  return (
    <main style={{ padding: 24, fontFamily: "system-ui, sans-serif" }}>
      <h1>KRS</h1>

      {galat && <p style={{ color: "crimson" }}>{galat.name}: {galat.message}</p>}

      {data && (
        <ul>
          {data.map((m) => (
            <li key={m.kode}>
              {m.kode} - {m.nama} ({m.sks} SKS)
            </li>
          ))}
        </ul>
      )}
    </main>
  );
}
