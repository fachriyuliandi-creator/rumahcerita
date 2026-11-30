import datetime
import random
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

REKOMENDASI = {
    "senang": {
        "emoji": "😄",
        "warna": "#10b981",
        "bg": "linear-gradient(135deg, #d1fae5 0%, #fef08a 100%)",
        "lagu": [
            "Tulus - Hati-Hati di Jalan (Upbeat Remix)",
            "Pharrell Williams - Happy",
            "Perunggu - Ini Abadi",
            "RAN - Pandangan Pertama"
        ],
        "kutipan": "Kebahagiaan itu menular, bagikan energi positifmu hari ini!",
        "aktivitas": [
            "Catat 3 hal kecil yang kamu syukuri hari ini.",
            "Rayakan pencapaianmu bersama teman atau orang terdekat.",
            "Putar lagu favoritmu dan abadikan momen baik ini."
        ],
    },
    "sedih": {
        "emoji": "😢",
        "warna": "#3b82f6",
        "bg": "linear-gradient(135deg, #dbeafe 0%, #e0e7ff 100%)",
        "lagu": [
            "Nadin Amizah - Semua Aku Dirayakan",
            "Banda Neira - Sampai Jadi Debu",
            "Coldplay - Fix You"
        ],
        "kutipan": "Tidak apa-apa merasa sedih. Badai pasti berlalu pelan-pelan.",
        "aktivitas": [
            "Tarik napas dalam-dalam selama 4 detik dan minum segelas air putih.",
            "Tuangkan seluruh isi pikiranmu di catatan tanpa perlu menghakimi diri sendiri.",
            "Istirahat sejenak dari media sosial dan dengarkan musik yang menenangkan."
        ],
    },
    "stres": {
        "emoji": "😫",
        "warna": "#ef4444",
        "bg": "linear-gradient(135deg, #fee2e2 0%, #ffedd5 100%)",
        "lagu": [
            "Marconi Union - Weightless",
            "Lofi Hip Hop - Chill Study Beats",
            "Hindua - Secukupnya"
        ],
        "kutipan": "Kamu sudah berusaha keras hari ini. Istirahat sebentar bukan berarti menyerah.",
        "aktivitas": [
            "Jauhkan layar laptop/HP selama 10 menit dan lakukan peregangan ringan.",
            "Pecah pekerjaan besar menjadi 1-2 tugas kecil agar tidak terasa menumpuk.",
            "Cuci muka dengan air dingin untuk menyegarkan fokus."
        ],
    },
    "netral": {
        "emoji": "😐",
        "warna": "#6366f1",
        "bg": "linear-gradient(135deg, #e0f2fe 0%, #f3e8ff 100%)",
        "lagu": [
            "Pamungkas - To The Bone",
            "Acoustic Coffee Shop Instrumental",
            "Fourtwnty - Zona Nyaman"
        ],
        "kutipan": "Hari yang tenang juga sangat berharga. Nikmati ritmemu sendiri.",
        "aktivitas": [
            "Jalan santai sebentar di luar ruangan untuk mencari udara segar.",
            "Coba pelajari satu hal baru yang ringan dan menyenangkan.",
            "Rapikan meja belajar atau ruang kerjamu."
        ],
    },
}

KATA_KUNCI = {
    "senang": [
        "senang", "bahagia", "gembira", "semangat", "keren", "mantap",
        "suka", "lega", "berhasil", "lancar", "seru", "syukur", "bangga", "asik"
    ],
    "sedih": [
        "sedih", "kecewa", "nangis", "menangis", "galau", "sendiri",
        "hilang", "sakit hati", "murung", "sepi", "patah", "hampa", "gagal"
    ],
    "stres": [
        "stres", "stress", "capek", "lelah", "pusing", "deadline",
        "menumpuk", "cemas", "takut", "burnout", "panik", "sibuk", "penat", "overthinking"
    ],
}

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
 <h1>RumahCerita</h1>
  <style>
    :root {
      --primary: #2563eb;
      --text-main: #0f172a;
      --text-muted: #475569;
    }
    * { box-sizing: border-box; font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; }
    body {
      margin: 0;
      padding: 28px 18px;
      background: linear-gradient(135deg, #e0f2fe 0%, #f3e8ff 100%);
      color: var(--text-main);
      min-height: 100vh;
      transition: background 0.6s ease;
    }
    .container { max-width: 820px; margin: 0 auto; }
    
    .header {
      text-align: center;
      margin-bottom: 26px;
    }
    }
    .header h1 { margin: 0; font-size: 2.3rem; letter-spacing: -0.5px; }
    .header p { margin: 6px 0 0; color: var(--text-muted); font-size: 1rem; }

    .card {
      background: rgba(255, 255, 255, 0.88);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.7);
      border-radius: 20px;
      padding: 24px;
      box-shadow: 0 12px 32px rgba(15, 23, 42, 0.07);
      margin-bottom: 20px;
    }

    .input-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
      font-size: 0.9rem;
      font-weight: 600;
      color: #334155;
    }
    textarea {
      width: 100%;
      height: 115px;
      padding: 15px;
      border: 2px solid #e2e8f0;
      border-radius: 14px;
      font-size: 1rem;
      background: #ffffff;
      resize: vertical;
      outline: none;
      transition: border-color 0.2s, box-shadow 0.2s;
    }
    textarea:focus {
      border-color: #2563eb;
      box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1);
    }

    .actions {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-top: 14px;
      flex-wrap: wrap;
    }
    .preset-group { display: flex; gap: 8px; flex-wrap: wrap; }
    button {
      padding: 11px 18px;
      border: none;
      border-radius: 12px;
      font-size: 0.92rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    button:active { transform: scale(0.97); }
    .btn-primary {
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      color: #fff;
      box-shadow: 0 4px 14px rgba(37, 99, 235, 0.3);
      padding: 12px 24px;
    }
    .btn-primary:hover { filter: brightness(1.06); }
    .btn-chip {
      background: #f1f5f9;
      color: #334155;
      font-size: 0.85rem;
      padding: 8px 13px;
    }
    .btn-chip:hover { background: #e2e8f0; }
    .btn-danger-ghost {
      background: transparent;
      color: #ef4444;
      font-size: 0.85rem;
      padding: 6px 12px;
    }
    .btn-danger-ghost:hover { background: #fee2e2; }

    /* Hasil Analisis */
    .result-box {
      display: none;
      border-top: 6px solid #10b981;
      animation: slideUp 0.35s ease;
    }
    .result-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      margin-bottom: 16px;
    }
    .mood-badge {
      display: inline-flex;
      align-items: center;
      gap: 12px;
      font-size: 1.7rem;
      font-weight: 800;
    }
    .keyword-tags {
      display: flex;
      gap: 6px;
      flex-wrap: wrap;
    }
    .tag {
      background: #f1f5f9;
      color: #334155;
      padding: 4px 10px;
      border-radius: 8px;
      font-size: 0.8rem;
      font-weight: 600;
    }

    .rec-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
    }
    .rec-item {
      background: #ffffff;
      border: 1px solid #e2e8f0;
      padding: 14px 16px;
      border-radius: 14px;
    }
    .rec-item.full { grid-column: 1 / -1; }
    .rec-item strong {
      display: block;
      color: #64748b;
      font-size: 0.8rem;
      text-transform: uppercase;
      letter-spacing: 0.4px;
      margin-bottom: 6px;
    }
    .rec-item span { font-size: 0.98rem; font-weight: 500; color: #1e293b; }

    /* Statistik & Grafik Batang */
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      margin-bottom: 18px;
    }
    .stat-pill {
      background: #ffffff;
      padding: 14px 10px;
      border-radius: 14px;
      border: 1px solid #e2e8f0;
      text-align: center;
    }
    .stat-pill .num { display: block; font-size: 1.5rem; font-weight: 800; margin-bottom: 2px; }
    .stat-pill .lbl { font-size: 0.85rem; color: #475569; font-weight: 600; }
    .bar-bg {
      height: 6px;
      background: #e2e8f0;
      border-radius: 99px;
      margin-top: 8px;
      overflow: hidden;
    }
    .bar-fill {
      height: 100%;
      width: 0%;
      border-radius: 99px;
      transition: width 0.4s ease;
    }

    .history-list { list-style: none; padding: 0; margin: 0; }
    .history-list li {
      padding: 12px 14px;
      background: #ffffff;
      border: 1px solid #f1f5f9;
      border-radius: 12px;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      font-size: 0.92rem;
    }
    @media (max-width: 600px) {
      .rec-grid { grid-template-columns: 1fr; }
      .stats-grid { grid-template-columns: repeat(2, 1fr); }
    }
    @keyframes slideUp {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="header">
      <h1>RumahCerita</h1>
      <p>Deteksi suasana hati dari catatan harianmu & dapatkan rekomendasi instan</p>
    </div>

    <!-- Card Input -->
    <div class="card">
      <div class="input-header">
        <span>📝 Bagaimana perasaanmu hari ini?</span>
        <span id="charCount" style="color: #94a3b8; font-weight: 400;">0 karakter</span>
      </div>
      <textarea id="inputCatatan" oninput="updateChar()" placeholder="Ceritakan harimu di sini... (Tekan Ctrl + Enter untuk langsung analisis)"></textarea>
      
      <div class="actions">
        <div class="preset-group">
          <button class="btn-chip" onclick="isiContoh('senang')">😄 Contoh Senang</button>
          <button class="btn-chip" onclick="isiContoh('sedih')">😢 Contoh Sedih</button>
          <button class="btn-chip" onclick="isiContoh('stres')">😫 Contoh Stres</button>
        </div>
        <button class="btn-primary" id="btnAnalisis" onclick="analisisMood()">🔍 Analisis Mood</button>
      </div>
    </div>

    <!-- Card Hasil -->
    <div id="hasilCard" class="card result-box">
      <div class="result-top">
        <div class="mood-badge">
          <span id="hasilEmoji" style="font-size: 2.2rem;">😄</span>
          <div>
            <div id="hasilLabel" style="line-height: 1.1;">SENANG</div>
            <div id="hasilKeyakinan" style="font-size: 0.8rem; font-weight: 600; color: #64748b;"></div>
          </div>
        </div>
        <div class="keyword-tags" id="hasilTags"></div>
      </div>

      <div class="rec-grid">
        <div class="rec-item full">
          <strong>💬 Kutipan Untukmu</strong>
          <span id="hasilKutipan"></span>
        </div>
        <div class="rec-item">
          <strong>🎵 Rekomendasi Lagu</strong>
          <span id="hasilLagu"></span>
        </div>
        <div class="rec-item">
          <strong>🏃 Saran Aktivitas</strong>
          <span id="hasilAktivitas"></span>
        </div>
      </div>
    </div>

    <!-- Card Statistik & Riwayat -->
    <div class="card">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px;">
        <h3 style="margin: 0;">📊 Statistik & Riwayat Sesi</h3>
        <button class="btn-danger-ghost" onclick="resetRiwayat()">🗑️ Reset Sesi</button>
      </div>

      <div class="stats-grid">
        <div class="stat-pill">
          <span class="num" id="count-senang" style="color: #10b981;">0</span>
          <span class="lbl">😄 Senang</span>
          <div class="bar-bg"><div class="bar-fill" id="bar-senang" style="background: #10b981;"></div></div>
        </div>
        <div class="stat-pill">
          <span class="num" id="count-sedih" style="color: #3b82f6;">0</span>
          <span class="lbl">😢 Sedih</span>
          <div class="bar-bg"><div class="bar-fill" id="bar-sedih" style="background: #3b82f6;"></div></div>
        </div>
        <div class="stat-pill">
          <span class="num" id="count-stres" style="color: #ef4444;">0</span>
          <span class="lbl">😫 Stres</span>
          <div class="bar-bg"><div class="bar-fill" id="bar-stres" style="background: #ef4444;"></div></div>
        </div>
        <div class="stat-pill">
          <span class="num" id="count-netral" style="color: #6366f1;">0</span>
          <span class="lbl">😐 Netral</span>
          <div class="bar-bg"><div class="bar-fill" id="bar-netral" style="background: #6366f1;"></div></div>
        </div>
      </div>

      <ul id="daftarRiwayat" class="history-list">
        <li style="color: #94a3b8; justify-content: center;">Belum ada riwayat analisis pada sesi ini.</li>
      </ul>
    </div>
  </div>

  <script>
    let riwayat = JSON.parse(localStorage.getItem("moodify_riwayat") || "[]");

    // Shortcut Ctrl + Enter untuk analisis cepat
    document.getElementById("inputCatatan").addEventListener("keydown", function(e) {
      if (e.ctrlKey && e.key === "Enter") analisisMood();
    });

    function updateChar() {
      const len = document.getElementById("inputCatatan").value.length;
      document.getElementById("charCount").textContent = `${len} karakter`;
    }

    function isiContoh(tipe) {
      const contoh = {
        senang: "Hari ini presentasi project berjalan lancar dan berhasil mendapat nilai bagus, senang banget!",
        sedih: "Rasanya agak kecewa dan sedih karena rencana hari ini batal mendadak.",
        stres: "Deadline tugas menumpuk minggu ini bikin kepala pusing dan capek banget."
      };
      document.getElementById("inputCatatan").value = contoh[tipe];
      updateChar();
    }

    async function analisisMood() {
      const inputEl = document.getElementById("inputCatatan");
      const catatan = inputEl.value.trim();

      if (!catatan) {
        alert("Silakan tulis cerita atau perasaanmu terlebih dahulu.");
        return;
      }

      const btn = document.getElementById("btnAnalisis");
      btn.textContent = "⏳ Menganalisis...";
      btn.disabled = true;

      try {
        const response = await fetch("/api/analisis", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ catatan: catatan })
        });

        const data = await response.json();
        if (!response.ok) {
          alert(data.error || "Terjadi kesalahan.");
          return;
        }

        tampilkanHasil(data);
        riwayat.unshift(data);
        localStorage.setItem("moodify_riwayat", JSON.stringify(riwayat));
        renderStatistikDanRiwayat();
      } catch (err) {
        alert("Gagal terhubung ke server Python.");
      } finally {
        btn.textContent = "🔍 Analisis Mood";
        btn.disabled = false;
      }
    }

    function tampilkanHasil(data) {
      // Ubah background halaman mengikuti mood
      document.body.style.background = data.bg;

      const card = document.getElementById("hasilCard");
      card.style.display = "block";
      card.style.borderTopColor = data.warna;

      document.getElementById("hasilEmoji").textContent = data.emoji;
      document.getElementById("hasilLabel").textContent = data.label;
      document.getElementById("hasilLabel").style.color = data.warna;
      document.getElementById("hasilKeyakinan").textContent = `Tingkat kecocokan: ${data.akurasi}%`;
      document.getElementById("hasilKutipan").textContent = data.kutipan;
      document.getElementById("hasilLagu").textContent = data.lagu;
      document.getElementById("hasilAktivitas").textContent = data.aktivitas;

      const tagsEl = document.getElementById("hasilTags");
      if (data.kata_terdeteksi.length > 0) {
        tagsEl.innerHTML = data.kata_terdeteksi.map(k => `<span class="tag">#${k}</span>`).join("");
      } else {
        tagsEl.innerHTML = `<span class="tag">#umum</span>`;
      }
    }

    function renderStatistikDanRiwayat() {
      const hitungan = { senang: 0, sedih: 0, stres: 0, netral: 0 };
      riwayat.forEach(item => {
        if (hitungan[item.mood] !== undefined) hitungan[item.mood]++;
      });

      const total = riwayat.length || 1;
      ["senang", "sedih", "stres", "netral"].forEach(m => {
        document.getElementById(`count-${m}`).textContent = hitungan[m];
        const persen = riwayat.length === 0 ? 0 : Math.round((hitungan[m] / total) * 100);
        document.getElementById(`bar-${m}`).style.width = `${persen}%`;
      });

      const listEl = document.getElementById("daftarRiwayat");
      if (riwayat.length === 0) {
        listEl.innerHTML = `<li style="color: #94a3b8; justify-content: center;">Belum ada riwayat analisis pada sesi ini.</li>`;
        return;
      }

      listEl.innerHTML = riwayat.map(item => `
        <li>
          <span>${item.emoji} <strong style="color:${item.warna}">${item.label}</strong> — "${item.catatan}"</span>
          <small style="color: #64748b; white-space: nowrap;">${item.waktu}</small>
        </li>
      `).join("");
    }

    function resetRiwayat() {
      if (!confirm("Hapus semua riwayat sesi ini?")) return;
      riwayat = [];
      localStorage.removeItem("moodify_riwayat");
      document.getElementById("hasilCard").style.display = "none";
      document.body.style.background = "linear-gradient(135deg, #e0f2fe 0%, #f3e8ff 100%)";
      renderStatistikDanRiwayat();
    }

    // Muat riwayat saat halaman pertama dibuka
    renderStatistikDanRiwayat();
  </script>
</body>
</html>
"""


def deteksi_mood(teks: str):
    teks_bersih = teks.lower()
    skor = {"senang": 0, "sedih": 0, "stres": 0}
    kata_cocok = {"senang": [], "sedih": [], "stres": []}

    for mood, daftar_kata in KATA_KUNCI.items():
        for kata in daftar_kata:
            if kata in teks_bersih:
                skor[mood] += 1
                kata_cocok[mood].append(kata)

    mood_tertinggi = max(skor, key=skor.get)
    total_cocok = sum(skor.values())

    if skor[mood_tertinggi] == 0:
        return "netral", [], 75

    akurasi = min(98, 70 + (skor[mood_tertinggi] * 10))
    return mood_tertinggi, kata_cocok[mood_tertinggi], akurasi


@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route("/api/analisis", methods=["POST"])
def analisis():
    payload = request.get_json() or {}
    catatan = payload.get("catatan", "").strip()

    if not catatan:
        return jsonify({"error": "Catatan tidak boleh kosong."}), 400

    mood, kata_terdeteksi, akurasi = deteksi_mood(catatan)
    data = REKOMENDASI[mood]

    hasil = {
        "mood": mood,
        "label": mood.upper(),
        "emoji": data["emoji"],
        "warna": data["warna"],
        "bg": data["bg"],
        "akurasi": akurasi,
        "kata_terdeteksi": kata_terdeteksi,
        "catatan": catatan,
        "kutipan": data["kutipan"],
        "lagu": random.choice(data["lagu"]),
        "aktivitas": random.choice(data["aktivitas"]),
        "waktu": datetime.datetime.now().strftime("%H:%M:%S"),
    }
    return jsonify(hasil)


if __name__ == "__main__":
    app.run(debug=True)