# Verifikasi Independen Angka & Klaim

Video: **I Tested 400 Trading Algos, Here's What Made Them Win** — Unbiased Trading (`-in9mN9rXdk`, upload 2026-12-29).
Skrip: `verify_claims.py` · Hasil mentah: `verification_results.json` · Data: `btc_yahoo_daily.csv` (Yahoo Finance BTC-USD, snapshot 2026-12-30).

---

## 1. Matematika multiple testing & statistik

| Klaim di video | Perhitungan independen | Verdict |
|---|---|---|
| 10 filter → 1.024 versi | 2^10 = 1.024 | ✅ Benar |
| 20 filter → lebih dari 1 juta versi | 2^20 = 1.048.576 | ✅ Benar |
| Dari 1.024 strategi koin, ~56 menunjukkan win rate ≥80% dari 10 trade | P(X≥8 dari 10, p=0,5) = 56/1.024 = 5,46875%; ekspektasi = 56,0 | ✅ Benar persis |
| 8 menang dari 10 → win rate riil 44%–97% | Clopper-Pearson exact 95% CI = 44,39%–97,48% | ✅ Benar (dibulatkan) |
| Dua strategi uncorrelated, split 50/50 → ayunan ~29% lebih kecil | 1 − √(0,5) = 29,29% (syarat: vol sama, ρ=0, biaya nol) | ✅ Benar dengan asumsi itu |

### Tambahan yang memperkuat poin video

| Statistik | Nilai |
|---|---|
| Peluang minimal satu dari 1.024 koin-flip menang 10/10 | **63,23%** |
| Peluang minimal satu dari 1.024 menang ≥9/10 | **99,9984%** |
| Peluang minimal satu dari 1.024 menang ≥8/10 | **≈100%** |
| Jumlah trade untuk membedakan WR 55% vs 50% (α=5%, power 80%) | **±1.562 trade** |
| Jumlah trade untuk membedakan WR 60% vs 50% | **±385 trade** |

### Diversifikasi: pengurangan volatilitas portofolio 50/50

Rumus: σ_portfolio = σ × √((1+ρ)/2); pengurangan = 1 − √((1+ρ)/2).

| Korelasi ρ | Pengurangan ayunan |
|---|---|
| −0,5 | 50,00% |
| 0,0 | **29,29%** |
| 0,25 | 20,94% |
| 0,5 | 13,40% |
| 0,75 | 6,46% |
| 1,0 | 0% |

> Catatan: 29% adalah kasus terbaik (ρ=0, vol sama, tanpa biaya). Korelasi nyata tidak konstan dan cenderung naik saat krisis.

---

## 2. Reproduksi strategi 50-day MA Bitcoin

Aturan: long BTC jika close > SMA50 (rata-rata 50 hari), selain itu cash. Spot long-only, tanpa leverage.
Dua mode: `same_close` (sinyal dan eksekusi di close yang sama, sedikit idealis) dan `lag` (sinyal dari close kemarin, return close-ke-close berikutnya, lebih realistis). Fee dikenakan per switch posisi.

| Periode | Asumsi | Strategi | Buy & Hold | Max DD | Trade | Win rate | CAGR |
|---|---|---:|---:|---:|---:|---:|---:|
| 2017-01-01 → 2026-12-29 | same close, fee 0 | **$2.306.174** (230,6x) | $481.137 (48,1x) | −57,4% | 93 | 26,9% | 72,4% |
| 2017-01-01 → 2026-12-29 | lag 1 hari, fee 0,1%/switch | **$1.644.303** (164,4x) | $481.137 (48,1x) | −62,5% | 93 | 35,5% | 66,7% |
| 2017-08-01 → 2026-12-29 | lag 1 hari, fee 0,1% | **$933.808** (93,4x) | $176.705 (17,7x) | −62,5% | 88 | 34,1% | 62,0% |
| 2017-10-01 → 2026-05-01 | same close, fee 0 | **$958.060** (95,8x) | $177.529 (17,8x) | −57,4% | 81 | 25,9% | 70,2% |
| 2017-10-01 → 2026-05-01 | lag 1 hari, fee 0 | **$702.975** (70,3x) | $177.529 (17,8x) | −61,5% | 81 | 34,6% | 64,2% |
| 2017-10-01 → 2026-05-01 | lag 1 hari, fee 0,05% | **$648.591** (64,9x) | $177.529 (17,8x) | −62,0% | 81 | 34,6% | 62,6% |
| 2017-10-01 → 2026-05-01 | lag 1 hari, fee 0,1% | **$598.389** (59,8x) | $177.529 (17,8x) | −62,5% | 81 | 34,6% | 61,1% |
| 2017-10-01 → 2026-12-29 | same close, fee 0 | **$1.104.366** (110,4x) | $109.073 (10,9x) | −57,4% | 86 | 25,6% | 66,4% |
| 2017-10-01 → 2026-12-29 | lag 1 hari, fee 0,1% | **$667.417** (66,7x) | $109.073 (10,9x) | −62,5% | 86 | 33,7% | 57,5% |

### Interpretasi

1. **Arah klaim benar**: strategi 50-day MA mengalahkan buy & hold besar-besaran; drawdown ~57%–63% (klaim video: 64%, $10k → $3.600); win rate ~26% pada mode same-close (klaim: "about one in four trades").
2. **Angka persisnya period-dependent**: klaim "$10k → $672k vs $174k" cocok dengan backtest yang mulai sekitar **Okt 2017** dan berakhir sekitar **Mei 2026** (saat strategi dibagikan di X), dengan biaya ~0,03–0,1% per switch dan eksekusi lag 1 hari. B&H $174k cocok dengan harga BTC ~$78k (Mei 2026) dari start ~$4.4k (Okt 2017).
3. **Jika dihitung sampai tanggal upload video (29 Des 2026)**: B&H dari Okt 2017 hanya ~$109k (BTC ~$48k), bukan $174k; strategi ~$0,6M–$1,1M tergantung biaya/eksekusi. Video tidak menyebut tanggal mulai/selesai dan asumsi biaya → **tidak bisa direproduksi persis dari video saja**.
4. **Start date sangat memengaruhi hasil**: mulai Jan 2017 memberi 164x–231x; mulai Okt 2017 memberi 60x–110x. Memilih 2017 tanpa tanggal spesifik adalah ambiguity yang material.

---

## 3. Klaim AQR & sumber eksternal

| Klaim video | Pengecekan | Verdict |
|---|---|---|
| AQR menguji trend following sejak 1880, konsisten profit "over the next 110 years" | AQR, Hurst–Ooi–Pedersen (2017), *A Century of Evidence on Trend-Following Investing*, JPM: data 1880–2016 (137 tahun), 67 pasar, positif di setiap dekade; abstrak AQR sendiri memakai frasa "consistently profitable over the next 110 years" | ✅ Sumber cocok; "110 tahun" adalah frasa abstrak AQR, data sebenarnya 137 tahun |
| "Still more than doubled since the start of 2022" | Tidak ada di paper 2017; kemungkinan mengacu ke indeks/fund trend following terbaru; video tidak menyebut nama indeks/sumber | ⚠️ Tidak terverifikasi dari video |
| Jim Simons: "Everything is to some extent a compromise. Not everything can be perfect." | Kutipan ditemukan di arsip kutipan (2006); bukan bagian dari paper | ✅ Ada sumber sekunder; konteks pidato tidak diverifikasi |

---

## 4. Klaim yang tidak bisa diverifikasi (anekdot)

- "400+ algos" yang diuji, ">$500k uang sendiri", "hedge funds/family funds membayar saya" — tidak ada track record/audit.
- Klien Jason: win rate 45% → 55%, lalu +100%/tahun — anekdot; video sendiri bilang "not normal".
- Klien walk-forward: 60% → 22% win rate; 7 trade/bulan vs 100 trade/2 bulan — anekdot ilustratif.
- Backtest $1,6 juta/tahun dengan max DD $650 — video sendiri membongkar (Heikin Ashi, 4 bulan data, ganti setting).
- Hedge fund meme coin: spread $1,10/$1,00, 4–5 bulan "printing money", lalu berhenti — anekdot.
- Klien "millions": 29% pengurangan ayunan — matematika benar untuk ρ=0, tetapi korelasi aktual klien tidak ditunjukkan.

---

## 5. Batasan verifikasi

- Data BTC dari Yahoo Finance (satu vendor); vendor lain bisa berbeda tipis. Tidak memodelkan funding, pajak, biaya exchange, spread, slippage, risiko custodian, atau leverage/likuidasi.
- Model 50-day MA mengasumsikan eksekusi di close (same_close) atau close berikutnya (lag); bukan model eksekusi order book.
- Perhitungan CI mengasumsikan trade independen dan strategi dipilih sebelum melihat data; jika strategi dipilih sebagai yang terbaik dari banyak variasi, CI ini terlalu optimis.
- Tidak ada akses ke data/backtest asli kreator; semua reproduksi adalah independent approximation.
