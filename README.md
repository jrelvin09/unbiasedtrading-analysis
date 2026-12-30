# Unbiased Trading (@UnbiasedTradingGoshawk) — Transkrip, Analisis & Review

Paket analisis video YouTube **"I Tested 400 Trading Algos, Here's What Made Them Win"** — Unbiased Trading (upload 29 Desember 2026, durasi 14:52), snapshot 30 Desember 2026.

## Mulai dari mana

1. **`ANALISIS_REVIEW.md`** — ringkasan eksekutif, peta video, bedah 7 pelajaran, verifikasi angka, reproduksi 50-day MA Bitcoin, review kritis, skor, checklist 7 pertanyaan, relevansi qTV, dan prompt siap pakai untuk ChatGPT.
2. **`verification/verification_summary.md`** — hasil cek matematika (1.024 varian, 56/1.024, CI 44–97%, pengurangan vol 29%) dan reproduksi backtest BTC 50-day MA.
3. **`metadata.json`** — metadata video, chapter, metrik snapshot, jumlah kata transkrip.
4. **`transcripts/`**:
   - `in9mN9rXdk.transcript.md` — transkrip timestamped + metadata video
   - `in9mN9rXdk.transcript.txt` — teks polos untuk di-upload ke ChatGPT/LLM
5. **`raw_vtt/in9mN9rXdk.en.vtt`** — subtitle auto YouTube (direkonstruksi dari snippet API).
6. **`verification/verify_claims.py`** — skrip Python yang menghitung ulang semua angka & backtest; jalankan `python verification/verify_claims.py`.

## Ringkasan singkat

- **Tesis video:** 7 hal yang membuat algo menang: (1) sederhana, (2) tahu alasan ekonominya sebelum backtest, (3) pahami harga dari edge publik (risk premium vs inefficiency), (4) tes dengan benar lewat kode dan data mentah (waspadai Heikin Ashi), (5) butuh cukup banyak trade, (6) ambil uang selagi ada & siapkan kill criteria, (7) tambahkan strategi yang tidak berkorelasi dan perhitungkan kapasitas.
- **Kekuatan:** kerangka riset yang benar dan actionable; matematika inti akurat; contoh konkret (Heikin Ashi, walk-forward manual 60%→22%, 8 dari 10, spread meme coin).
- **Kelemahan:** klaim "400 algos" dan hasil klien sebagian besar anekdot tanpa track record teraudit; angka BTC period-dependent (cocok dengan periode ~Okt 2017–Mei 2026, bukan sampai tanggal upload); video adalah funnel promosi workshop $5 (2 Jan 2027), mentorship Crypto Momentum Group, dan afiliasi broker Clear Street.
- **Verifikasi independen:** 2^10=1.024, 2^20=1.048.576, 56/1.024=5,46875% ✅; CI 8/10 = 44,39–97,48% ✅; pengurangan vol ρ=0 = 29,29% ✅. Reproduksi BTC 50-day MA dengan data Yahoo Finance: arah klaim benar; max DD ~57–63%, win rate ~26% (same-close) — konsisten dengan video; angka $672k/$174k cocok dengan Okt 2017 → ~Mei 2026 + biaya ~0,03–0,1%/switch.
- **Skor:** edukasi 8/10; sebagai bukti profitabilitas kreator 3/10.

> **English quick verdict:** A well-produced, mostly sound educational video on robust algo research (simplicity, economic rationale, realistic backtesting, sample size, edge decay, diversification). The math checks out (56/1024, 44–97% CI, 29% vol reduction) and our independent BTC 50-day MA replication confirms the direction and risk profile, though the exact dollar figures are period/cost-dependent. Evidence for the "400 algos" and client results is anecdotal, and the video funnels to a paid workshop, mentorship, and broker affiliate — treat it as a thinking framework, not proof of profitability.

## Daftar video

| Video ID | Tanggal | Durasi | Views / Likes / Komentar | Judul |
|---|---|---|---|---|
| `-in9mN9rXdk` | 2026-12-29 | 14:52 | 25.292 / 338 / 28 | I Tested 400 Trading Algos, Here's What Made Them Win |

## Catatan transkrip

Transkrip berasal dari subtitle otomatis YouTube (auto-caption) berbahasa Inggris. Rolling duplicate dibersihkan; timestamp menandai awal paragraf. Salah dengar istilah teknis dimungkinkan (mis. "Vist premium" = *risk premium*). Untuk analisis citasi, cek timestamp di `raw_vtt/`.

## Isi paket

```
README.md
ANALISIS_REVIEW.md
metadata.json
transcripts/in9mN9rXdk.transcript.md
transcripts/in9mN9rXdk.transcript.txt
raw_vtt/in9mN9rXdk.en.vtt
verification/verify_claims.py
verification/verification_results.json
verification/verification_summary.md
verification/btc_yahoo_daily.csv
unbiasedtrading-400algos-analysis-2026-12-30.zip
```

Hak konten video tetap milik kreator aslinya; paket ini untuk analisis pribadi/riset, bukan nasihat investasi.
