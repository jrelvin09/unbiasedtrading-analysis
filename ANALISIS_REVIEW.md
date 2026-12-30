# Analisis & Review: "I Tested 400 Trading Algos, Here's What Made Them Win"

- Video ID: `-in9mN9rXdk`
- URL: https://www.youtube.com/watch?v=-in9mN9rXdk
- Channel: **Unbiased Trading** (@UnbiasedTradingGoshawk) — 61,3 rb subscriber saat snapshot
- Kreator: **Mounir** (per halaman workshop; mengklaim 25 tahun, London/Dubai, menjalankan 10 algo live)
- Upload: **2026-12-29 21:20 WIB** (14:20 UTC)
- Durasi: **14:52** (892 detik)
- Snapshot metrik (30 Des 2026): **25.292 views / 338 likes / 28 komentar**
- Transkrip: auto-caption Inggris, 510 snippet, **3.696 kata**
- Kategori: Edukasi / algorithmic trading
- Catatan: transkrip berasal dari subtitle otomatis YouTube; salah dengar istilah teknis dimungkinkan (mis. "Vist premium" = *risk premium*). Angka penting dicek ulang secara independen di folder `verification/`.

---

## 1. Ringkasan eksekutif

Video ini adalah presentasi 7 pelajaran dari seseorang yang mengklaim telah menguji 400+ algoritma trading, dengan hook pembuka: backtest yang terlihat sempurna ($1,6 juta/tahun, max drawdown $650) justru mencurigakan, sedangkan klien dengan win rate 55% yang kemudian menghasilkan 100%/tahun adalah contoh "yang benar". Tujuh pelajaran itu adalah:

1. **Sederhanakan** — jangan menumpuk filter; setiap filter menambah ruang pencarian dan risiko overfitting.
2. **Tahu alasan ekonominya sebelum backtest** — siapa yang membayar, kenapa mereka terus membayar.
3. **Pahami harga dari edge publik** — risk premium bertahan karena menyakitkan (drawdown); inefficiency hilang saat diperebutkan.
4. **Tes dengan benar** — kode aturan secara literal, biarkan komputer mengambil setiap trade, jangan memilih trade secara manual; waspadai data sintetis seperti Heikin Ashi.
5. **Butuh cukup banyak trade** — 8 menang dari 10 tidak membuktikan win rate 80%; interval kepercayaannya 44%–97%.
6. **Ambil uang selagi ada** — edge bisa mati; tulis kriteria kapan alasan itu hilang.
7. **Tambahkan yang belum dimiliki** — diversifikasi dengan strategi yang tidak berkorelasi, dan perhitungkan kapasitas/eksekusi.

**Verdict singkat:** Ini adalah konten edukasi **berkualitas tinggi** untuk trader ritel yang membangun algo. Kerangkanya benar, matematikanya sebagian besar akurat, dan pesan intinya — *mulai dari alasan, pakai backtest untuk membantahnya, jangan percaya angka kecil* — sejalan dengan praktik riset kuantitatif yang baik. Namun **bukti di balik klaim "400 algos" dan hasil klien sebagian besar anekdot**, tidak ada track record teraudit, beberapa angka period-dependent/tidak dapat direproduksi persis, dan video ini adalah bagian dari funnel promosi (workshop $5, mentorship Crypto Momentum Group, afiliasi broker Clear Street). Nilai terbesarnya adalah **kerangka berpikir**, bukan bukti profitabilitas kreator atau strategi tertentu.

**Skor subjektif:** Kejelasan 9/10 · Akurasi konsep 8,5/10 · Bukti & verifikasi 4/10 · Independensi 3/10 · Actionability 8/10; **overall sebagai edukasi 8/10** (sebagai bukti profitabilitas kreator 3/10).

---

## 2. Peta video (timestamp)

| Waktu | Bab (YouTube) | Isi | Fungsi retoris |
|---|---|---|---|
| 0:00–0:48 | Which backtest would you pick? | Dua klien: backtest $1,6 juta/tahun dengan DD $650 vs klien win rate 55% yang kemudian +100%/tahun. Klaim kredensial: 8 tahun trading, >$500 rb uang sendiri, 400+ algo. | Hook, kontras, authority building |
| 0:48–2:42 | Lesson 1 | 10 filter → 1.024 versi; 56 dari 1.024 bisa menunjukkan ≥80% win rate dari 10 trade karena keberuntungan; 20 filter → >1 juta versi. Saran: hapus satu filter, lihat apa yang berubah. | Data snooping, complexity bias |
| 2:42–4:25 | Lesson 2 | Klien "Jason": saham small-cap <$1 miliar, membaca SEC filing (rencana jual saham baru, hampir kehabisan kas) untuk mengantisipasi berita. Win rate 45% → 55%, lalu +100%/tahun (diakui tidak normal). | Economic rationale, hypothesis-first |
| 4:25–6:49 | Lesson 3 | Strategi 50-day MA Bitcoin: $10 rb (2017) → ~$672 rb vs buy & hold ~$174 rb; AQR trend following sejak 1880; drawdown 64% ($10 rb → $3.600); 1 dari 4 trade profit; risk premium = uang di tengah jalan raya, inefficiency = uang di trotoar. | Risk premium vs inefficiency; harga dari edge publik |
| 6:49–8:06 | Lesson 4 | Klien walk-forward: merasa 60% win rate dengan winner 3x loser; setelah dikode ternyata 22% dan 100 trade dalam 2 bulan (bukan 14). Review chart manual = cherry-picking; aturan di kepala ≠ aturan di kode. | Code-as-spec; discretion bias |
| 8:06–9:27 | Inside the $1.6 million backtest | Backtest $1,6 juta memakai Heikin Ashi (harga sintetis, tidak bisa ditradingkan), hanya 4 bulan data tapi dilaporkan 12 bulan, dan setting diubah-ubah. | Data quality; overfitting; deteksi red flag |
| 9:27–10:20 | Lesson 5 | 8 menang dari 10 → true win rate 44%–97%; 4 bulan data = satu rezim pasar. | Statistical uncertainty; sample size |
| 10:20–12:29 | Lesson 6 | Promo workshop Jan 2; kutipan Jim Simons; hedge fund market making meme coin: spread $1,10/$1,00, 4–5 bulan "printing money", lalu berhenti. Tulis kriteria kapan alasan hilang (spread menutup, volume turun, kompetitor datang). | Edge decay; kill criteria |
| 12:29–13:49 | Lesson 7 | Klien dengan portofolio jutaan dollar ingin strategi yang tidak berkorelasi; dua strategi uncorrelated split 50/50 → ayunan ~29% lebih kecil; pasar kecil kurang efisien tapi kapasitas terbatas ($1 juta sudah menggerakkan harga); masuk/keluar posisi adalah pekerjaan besar. | Diversifikasi; kapasitas; eksekusi |
| 13:49–14:24 | What the winners knew | "Mereka mulai dari alasan, lalu memakai backtest untuk mencoba membantahnya. Kebanyakan orang sebaliknya: menemukan backtest sempurna lalu mencari alasan untuk percaya." | Sintesis; falsification mindset |
| 14:24–14:52 | Starting algo trading in 2027 | CTA workshop live 2 Januari 2027 ("harga secangkir kopi"), ajakan ke video 10 algo live. | Monetisasi/funnel |

---

## 3. Tujuh pelajaran: klaim, verifikasi, nuansa, cara menguji

### 3.1 Pelajaran 1 — Sederhanakan (0:48–2:42)

**Klaim inti:**
- Strategi dengan 10 filter; klien mengakui hanya 4 yang benar-benar penting, 6 sisanya ada karena "lebih banyak = lebih baik".
- 10 filter biner = 2^10 = **1.024 versi**. AI (ChatGPT/Claude) akan dengan senang hati mengetes semuanya.
- Jika semua versi sebenarnya koin-flip dan masing-masing diberi 10 trade, sekitar **56 dari 1.024** akan menunjukkan win rate ≥80% — murni keberuntungan.
- 20 filter = **>1 juta versi**. Semakin kompleks, semakin buruk hasil live (pengalaman pribadi; pengecualian: market making/infrastruktur besar).
- Saran praktis: hapus satu filter, jalankan lagi. Kalau tidak banyak berubah, buang filter itu.

**Verifikasi matematis (independen):**
- 2^10 = 1.024 ✅; 2^20 = 1.048.576 ✅.
- P(X≥8 | n=10, p=0,5) = (C(10,8)+C(10,9)+C(10,10))/1024 = (45+10+1)/1024 = 56/1024 = **5,46875%** → ekspektasi **56,0** dari 1.024 ✅.
- Bahkan lebih ekstrem: peluang minimal satu dari 1.024 strategi koin mendapat **10/10 = 63,23%**; minimal satu mendapat **≥9/10 = 99,9984%**; minimal satu mendapat **≥8/10 ≈ 100%**. Jadi angka 56 yang disebut video bukan hanya benar — kesimpulannya lebih kuat dari yang disampaikan.
- Jika filter saling berkorelasi, jumlah percobaan independen efektif lebih kecil dari 1.024; tetapi seleksi tetap menggelembungkan hasil terbaik. Yang penting: **berapa banyak varian yang Anda coba**, bukan hanya berapa filter.

**Nuansa & batasan:**
- "Sederhana" bukan jaminan bebas overfitting. Strategi 1 parameter bisa tetap overfit jika dicoba di banyak aset, timeframe, dan periode lalu dipilih yang terbaik.
- Uji "hapus satu filter" di data yang sama bisa menyesatkan: filter yang tampak penting mungkin sedang mencocokkan noise. Lakukan ablation di data out-of-sample, beberapa rezim, dan setelah biaya.
- Kompleksitas kadang bernilai nyata (market making, eksekusi, manajemen risiko portofolio) — video mengakui ini.
- Alat koreksi yang tidak disebut: *deflated Sharpe ratio*, *probability of backtest overfitting (PBO)*, Bonferroni/Benjamini-Hochberg, pre-registration, holdout yang benar-benar tidak disentuh.

**Cara menguji di strategi sendiri:**
- Tulis thesis inti dalam ≤3 kondisi. Setiap filter tambahan harus punya alasan ekonomi/struktural, bukan "karena terlihat lebih bagus".
- Buat tabel ablation: filter dihapus → metrik OOS (expectancy, Sharpe, max DD, jumlah trade, biaya). Laporkan juga berapa banyak kombinasi yang Anda coba.
- Hitung *deflated Sharpe* atau bandingkan hasil terbaik dengan distribusi hasil acak (permutation test).

---

### 3.2 Pelajaran 2 — Tahu kenapa uangnya ada sebelum mengetes (2:42–4:25)

**Klaim inti:**
- Klien "Jason" mengalami tahun rugi; win rate ~45%; kesulitan menentukan stop/target.
- Ia jago menjelaskan **kenapa uangnya ada**: trading saham small-cap (<$1 miliar market cap). Jika perusahaan mengajukan dokumen SEC yang memungkinkan penjualan saham baru (shelf/ATM) dan hampir kehabisan kas, Anda bisa menduga berita berikutnya sebelum headline keluar.
- Setelah strategi dijalankan di data riil dengan cukup banyak trade, win rate naik 45% → 55%; tak lama kemudian +100% dalam setahun (video menegaskan ini **tidak normal**).
- Pertanyaan uji: "Dalam satu kalimat, siapa yang membayar Anda dan kenapa mereka akan terus membayar?"
- Risk premium vs inefficiency: inefficiency = uang di trotoar (diambil orang pertama, lalu hilang); risk premium = uang di tengah jalan raya (semua melihat, tapi harus berani mengambil risikonya).
- "Kalau Anda bisa mengucapkannya dengan lantang, orang lain juga bisa" — maka edge publik hanya bertahan jika ada alasan struktural (risiko/perilaku).

**Yang benar / kuat:**
- **Hypothesis-first** adalah praktik riset yang benar. Backtest berfungsi untuk membantah thesis, bukan mencari thesis setelah data.
- Pertanyaan "siapa yang membayar Anda?" memaksa spesifikasi counterparty, constraint, dan risiko yang ditanggung. Ini membedakan edge dari noise.
- Pembedaan risk premium vs inefficiency berguna: risk premium bisa bertahan meski publik karena orang tidak mau menanggung drawdown/tracking error; inefficiency cenderung mengecil saat diperebutkan.
- Contoh small-cap SEC filing masuk akal secara mekanisme: shelf registration/ATM + cash runway pendek → risiko dilusi/penawaran saham; literatur *seasoned equity offerings* mendokumentasikan reaksi negatif saat pengumuman penerbitan saham. Tetapi detail aturan (long/short, holding period, jenis filing, filter likuiditas) tidak diberikan, jadi **tidak reproducible dari video**.

**Nuansa & batasan:**
- "Alasan" bisa menjadi **just-so story** (narrative fallacy). Tanpa mekanisme yang bisa difalsifikasi, "karena orang panik" sama tidak bergunanya dengan "karena backtest naik".
- Uji yang baik: sebutkan (a) counterparty, (b) constraint yang membuat mereka tetap mau membayar, (c) proxy yang bisa diukur, (d) kondisi yang membuat thesis gagal.
- Contoh 100%/tahun adalah **outlier + survivorship**: kita mendengar Jason yang berhasil, bukan klien lain dengan "alasan" bagus yang tetap gagal. Video tidak menyebut base rate.
- Untuk small-cap: biaya borrow/locate, spread lebar, slippage, risiko halt/delisting, kapasitas kecil, dan isu legal (informasi non-publik/insider) tidak dibahas.
- Edge publik tidak otomatis hilang: McLean & Pontiff (2016) menemukan 97 prediktor return historis mengalami penurunan ~26% out-of-sample dan ~58% setelah publikasi — menyusut, tapi tidak selalu nol. Sebagian karena *limits to arbitrage* (Shleifer & Vishny, 1997): modal terbatas, horizon pendek, dan risiko membuat mispricing bertahan.

**Cara menguji di strategi sendiri:**
- Tulis **one-sentence thesis**: "Kami mendapat X karena pihak Y menghadapi constraint Z dan membayar premi/kerugian W; thesis gagal jika ...".
- Daftarkan minimal satu **observable proxy** untuk constraint tersebut (mis. spread, filing count, short interest, cash runway, redemption flow).
- Sebelum backtest, tulis prediksi: di rezim apa strategi harus untung/rugi. Setelah backtest, cek apakah polanya sesuai prediksi — bukan hanya apakah equity curve naik.

---

### 3.3 Pelajaran 3 — Harga dari edge publik: risk premium vs inefficiency (4:25–6:49)

**Klaim inti:**
- Strategi 50-day MA Bitcoin: jika Bitcoin di atas rata-rata 50 hari, pegang/beli; jika di bawah, jual dan cash.
- Backtest: $10.000 di 2017 → sekitar **$672.000** saat diposting; buy & hold → sekitar **$174.000**.
- AQR menguji trend following sejak 1880, konsisten profit "over the next 110 years"; "still more than doubled since the start of 2022".
- Harganya: pernah **turun 64%** ($10.000 → ~$3.600); hanya **~1 dari 4 trade** yang profit. Anda salah berkali-kali, lalu satu winner besar membayar semuanya.
- Karena itu publik bukan masalah: ini **risk premium** — dibayar untuk menanggung risiko yang orang lain tidak mau tanggung. Analogi: uang di tengah jalan raya vs uang di trotoar.
- Kutipan Jim Simons: "Everything is to some extent a compromise. Not everything can be perfect."

**Verifikasi independen (detail di `verification/verification_summary.md`):**
- Data: Yahoo Finance BTC-USD daily, snapshot 30 Des 2026.
- **2017-01-01 → 2026-12-29** (same close, tanpa biaya): $10.000 → **$2,31 juta** (230,6x) vs buy & hold **$481 rb** (48,1x); max DD **−57,4%**; 93 trade; win rate **26,9%**; CAGR 72,4%.
- Versi lebih realistis (sinyal dari close kemarin, fee 0,1% per switch): $10.000 → **$1,64 juta** (164,4x) vs $481 rb; max DD **−62,5%**; win rate 35,5%.
- **2017-08-01 → 2026-12-29** (start ~$2,7 rb; B&H ~17,7x ≈ klaim $174 rb): strategi **$934 rb** (lag, fee 0,1%) vs B&H **$177 rb**; max DD −62,5%.
- **2017-10-01 → 2026-05-01** (periode yang cocok dengan klaim "diposting Mei 2026"): B&H **$177,5 rb** (17,8x); same-close tanpa biaya **$958 rb** (95,8x); lag 1 hari tanpa biaya **$703 rb** (70,3x); lag + fee 0,05% **$648,6 rb** (64,9x); lag + fee 0,1% **$598,4 rb**; max DD −57,4% (same close) s/d −62,5% (lag + fee); win rate 25,9% (same close) / 34,6% (lag).
- **2017-10-01 → 2026-12-29** (sampai tanggal upload): same close tanpa biaya **$1,10 juta** vs B&H **$109 rb**; lag + fee 0,1% **$667,4 rb** vs $109 rb.
- **Kesimpulan reproduksi:** arah klaim benar dan karakteristiknya cocok (drawdown ~57–63% vs klaim 64%; win rate ~26% pada same-close vs klaim "1 in 4"). Angka persisnya **bergantung pada tanggal mulai/selesai dan asumsi biaya**. Klaim "$672k vs $174k" paling konsisten dengan backtest **Okt 2017 → sekitar Mei 2026** (saat strategi dibagikan di X), bukan sampai tanggal upload. Jika dihitung sampai 29 Des 2026, B&H dari Okt 2017 hanya ~$109 rb karena BTC turun ke ~$48 rb. Video tidak menyebut tanggal dan biaya → **tidak reproducible persis dari video saja**.

**AQR:**
- Paper: Hurst, Ooi, Pedersen (2017), *A Century of Evidence on Trend-Following Investing*, Journal of Portfolio Management. Data 1880–2016 (137 tahun), 67 pasar, 4 kelas aset; strategi time-series momentum konsisten positif di setiap dekade; abstrak AQR sendiri memakai frasa "consistently profitable over the next 110 years". ✅ Klaim sumber cocok (istilah "110 tahun" memang dari abstrak AQR; data riilnya 137 tahun).
- "Still more than doubled since the start of 2022": tidak ada di paper 2017; kemungkinan merujuk indeks/fund trend following terbaru, tetapi video tidak menyebut nama/sumber → **tidak terverifikasi**.

**Nuansa & batasan:**
- **Single asset, start date bull market**: BTC dari 2017 sangat dipengaruhi bull run 2017–2021 dan crash 2022; hasil 50-day MA sangat sensitif terhadap start/end date. Ini bukan bukti strategi akan berhasil di 2027+.
- **Survivorship**: BTC adalah aset yang selamat; banyak altcoin dengan pola serupa akan bangkrut.
- **Biaya tersembunyi**: fee trading, spread, slippage, pajak, funding/borrow (jika short/leverage), risiko exchange/custodian, dan waktu.
- **AQR ≠ BTC 50d MA**: AQR adalah strategi terdiversifikasi di 67 pasar dengan vol scaling; membandingkannya dengan satu koin adalah apples-to-oranges.
- **Risk premium tidak gratis**: drawdown 64% butuh disiplin dan sizing yang mampu bertahan; dengan leverage 2–3x, akun bisa margin call sebelum premium datang. "Public" tidak berarti "mudah".
- **Label "risk premium" bisa jadi alasan untuk menahan strategi yang sudah rusak**: perlu kriteria kapan penurunan adalah noise vs thesis break (lihat Pelajaran 6).
- Kutipan Jim Simons terverifikasi ada di arsip kutipan (konteks 2006), tetapi bukan bukti untuk klaim spesifik video.

**Cara menguji di strategi sendiri:**
- Klasifikasikan: apakah ini **risk premium** (drawdown adalah bagian dari kompensasi; bertahan selama risiko tetap ada) atau **inefficiency** (hilang saat diperebutkan)? Tulis bukti untuk klasifikasi itu.
- Hitung "harga" yang harus dibayar: max DD historis, lama underwater, win rate, tail loss, tahun-tahun buruk. Pastikan sizing membuat Anda bisa melewatinya.
- Uji sensitivitas start/end date dan periode rezim (bull/bear/sideways).

---

### 3.4 Pelajaran 4 — Tes dengan benar: biarkan komputer mengambil setiap trade (6:49–9:27)

**Klaim inti:**
- Klien melakukan "walk forward" manual berbulan-bulan: mencatat aturan, merasa win rate ~60% dan winner ~3x loser. Setelah aturan dikode literal: win rate **22%**; jumlah trade **100 dalam 2 bulan**, padahal dia mengira ~7/bulan (14 dalam 2 bulan).
- Penyebab: aturan di kepala dan aturan tertulis berbeda; saat melihat chart lama, orang mengingat trade yang menang dan "melewatkan" yang kalah; aturan longgar membuat komputer mengambil semua trade yang dulu di-skip manual.
- Backtest $1,6 juta juga berjalan di komputer, tetapi:
  - rata-rata winning trade >$10.000, sedangkan worst drop seluruh backtest hanya **$650** — terlalu bagus untuk benar;
  - memakai **Heikin Ashi** (candle halus): harga yang ditampilkan adalah campuran OHLC, bukan harga yang benar-benar ditradingkan; stop bisa tertembus di harga riil tanpa terdeteksi backtest;
  - **$1,6 juta untuk 12 bulan, padahal data hanya ~4 bulan**; angka didapat dengan mengubah setting.
- Saran: cek jenis candle yang dipakai; gunakan data mentah untuk testing, candle halus hanya untuk visual; jika perlu intra-bar, pakai tick data.

**Deep dive teknis:**
- **Heikin Ashi** bukan candle biasa:
  - HA close = (Open + High + Low + Close) / 4
  - HA open = (HA open sebelumnya + HA close sebelumnya) / 2
  - HA high = max(High riil, HA open, HA close); HA low = min(Low riil, HA open, HA close)
  - HA close/open adalah **rata-rata sintetis**, bukan level harga yang bisa dieksekusi. Backtest yang mengisi order di HA close/open, atau menaruh stop di HA low/high, memodelkan pasar yang tidak ada. HA juga memberi **lag** dan sinyal yang bisa "terlihat jelas" setelah fakta.
- **Cara benar**: sinyal boleh dihitung dari HA jika mau, tetapi fill, stop, target, slippage, dan P&L harus dihitung dari **raw OHLC/tick**; jika SL dan TP sama-sama tersentuh dalam satu candle, gunakan asumsi konservatif (SL dulu) atau data tick.
- **Data 4 bulan**: satu rezim pasar; meng-annualize menjadi 12 bulan bukan menambah informasi, hanya mengalikan noise. Mengubah setting untuk mencapai angka target = in-sample optimization.
- **Backtest engine masih bisa berbohong** meski "di komputer": look-ahead (memakai close bar sinyal untuk fill di close yang sama), timestamp/timezone, survivorship/delisting, corporate action, short/borrow constraint, fee/slippage, asumsi fill, urutan intrabar SL/TP, likuidasi/margin.
- **"Walk forward" manual bukan walk-forward yang valid**: walk-forward sejati menetapkan aturan sebelumnya, lalu menguji di periode berikutnya tanpa mengubah aturan berdasarkan hasil. Yang diceritakan adalah *manual review* yang penuh hindsight.

**Nuansa & batasan:**
- "Biarkan komputer mengambil setiap trade" adalah syarat perlu, bukan cukup. Komputer bisa salah kalau datanya salah atau aturannya ambigu.
- Klaim "60% → 22%" adalah anekdot yang tidak bisa diverifikasi, tetapi mekanismenya sangat umum dan penting.
- Video tidak membahas *backtest overfitting* secara formal (PBO, deflated Sharpe) atau *walk-forward optimization*.
- Saran "gunakan tick data" benar untuk intrabar, tetapi tick data mahal, besar, dan kualitasnya bervariasi (tidak ada trade size/quote lengkap di semua vendor).

**Cara menguji di strategi sendiri:**
- Tulis aturan sebagai pseudo-code deterministik (universe, timeframe, entry, exit, stop, target, sizing, filter, jam). Tidak boleh ada "lihat chart dan putuskan".
- Jalankan backtest event-driven; ekspor **trade log**; bandingkan jumlah trade dan win rate dengan catatan manual. Selisih = definisi aturan belum jelas.
- Audit data: raw vs adjusted, candle type, timezone, missing bars, delisting. Untuk intrabar: tick atau aturan konservatif SL-first.
- Hitung biaya realistis: spread, komisi, slippage, funding, pajak.

---

### 3.5 Pelajaran 5 — Butuh cukup banyak trade sebelum percaya (9:27–10:20)

**Klaim inti:**
- Orang berkata "pada jam ini pasar naik 8 dari 10 kali terakhir", lalu menganggap win rate 80%.
- 8 menang dari 10 → win rate riil bisa **44%–97%**; 10 trade tidak pernah cukup.
- 4 bulan data = satu jenis pasar; tidak tahu apa yang terjadi di rezim berikutnya.
- Saat seseorang menunjukkan win rate — termasuk kreator — tanyakan **berapa banyak trade** di baliknya.

**Verifikasi:**
- Clopper-Pearson exact 95% CI untuk 8/10 = **44,39%–97,48%** → video membulatkan "44% to 97%" ✅.
- Untuk membedakan win rate 55% vs 50% (α=5%, power 80%, aproksimasi normal) butuh **±1.562 trade**; untuk 60% vs 50% butuh **±385 trade**. (Ini belum memperhitungkan korelasi antar-trade, fat tail, dan multiple testing.)
- Jika strategi dipilih sebagai yang terbaik dari 1.024, CI 44–97% **tidak berlaku** — selection bias membuat true win rate tetap ~50% (lihat Pelajaran 1).

**Deep dive statistik:**
- **Win rate saja menyesatkan.** Yang menentukan expectancy: `E = WR × avgWin − (1−WR) × avgLoss`. Strategi 30% WR dengan payoff 3:1 bisa jauh lebih baik dari 70% WR dengan payoff 0,2:1.
- **Trade tidak independen**: trade overlap, periode volatilitas mengelompok, win rate bervariasi antar-rezim. Effective sample size < jumlah trade. Gunakan block bootstrap / Newey-West / analisis per rezim.
- **Ukuran sampel tidak memperbaiki selection bias.** Jika Anda mencoba 1.000 strategi dan memilih yang terbaik, n besar tidak menolong; yang menolong adalah holdout, koreksi multiple testing, dan pre-registrasi.
- **Ukuran sampel tidak memperbaiki data yang salah** (Heikin Ashi, survivorship, look-ahead).
- **Metrik yang perlu dilaporkan**: n trade, CI win rate, expectancy per trade, profit factor, average win/loss, max DD, drawdown duration, Sharpe/Sortino, CAGR, exposure, tail ratio, hasil per rezim, dan hasil OOS.

**Cara menguji di strategi sendiri:**
- Sebelum melihat hasil, tetapkan minimum n dan periode OOS.
- Laporkan CI (Clopper-Pearson/Wilson) dan bootstrap; jangan hanya titik estimasi.
- Pecah hasil per rezim (tren/chop, volatilitas tinggi/rendah, suku bunga naik/turun) dan per tahun.
- Gunakan *deflated Sharpe* / PBO jika Anda mencoba banyak variasi.

---

### 3.6 Pelajaran 6 — Ambil uang selagi ada: edge decay & kill criteria (10:20–12:29)

**Klaim inti:**
- Kutipan Jim Simons: anomali bisa acak, tapi dengan cukup data Anda tahu itu bukan acak; "these things fade after a while. Anomalies can get washed out."
- Hedge fund kecil trading meme coin: spread sangat lebar (contoh: orang beli $1,10, jual $1,00 → 10 sen per putaran); hampir tidak ada kompetitor; algo mereka "printing money every single day" selama **4–5 bulan**, lalu berhenti.
- Itu bukan kegagalan: itu **inefficiency** (uang di trotoar) yang diambil lebih dulu. Berbeda dengan risk premium Bitcoin, di mana drawdown adalah bagian dari kesepakatan.
- Sebelum live, tulis apa yang akan memberi tahu bahwa **alasannya sudah hilang**: spread menutup, volume turun, kompetitor masuk.
- "Risk premiums pay my bills... inefficiencies juice my returns."

**Deep dive:**
- **Alpha decay nyata**: McLean & Pontiff (2016) — 97 prediktor return: rata-rata turun ~26% out-of-sample dan ~58% setelah publikasi. Penyebab: statistical bias + price pressure dari investor yang sadar. Tetapi tidak semua edge hilang total; sebagian bertahan sebagai risk premium atau karena *limits to arbitrage*.
- **Market making bukan gratis**: spread adalah kompensasi untuk risiko inventory, adverse selection (order flow beracun), latency, dan counterparty/venue risk. Di meme coin, tambah risiko rug pull, unlock token, exchange outage, dan manipulasi.
- **Kill criteria yang baik** harus:
  - **observable** (bisa diukur otomatis: spread bps, volume, fill ratio, slippage, competitor count, rolling P&L);
  - **ex-ante** (ditulis sebelum live, bukan setelah drawdown);
  - **spesifik** (ambang angka dan durasi, mis. "spread median < 5 bps selama 10 hari" atau "rolling 60-day PnL < −2σ backtest");
  - **memisahkan noise vs thesis break** (drawdown dalam batas vs perubahan struktural).
- **Monitoring**: dashboard harian/mingguan; bandingkan live vs backtest; cek slippage dan fill; review berkala; siapkan skenario de-risk otomatis.
- **Nuansa**: "take the money while it lasts" bisa menjadi alasan untuk mengabaikan manajemen risiko. Anda tetap butuh sizing, stop, dan batas kerugian. Anekdot "4–5 bulan printing money" tidak diverifikasi; tidak ada angka P&L, ukuran posisi, atau berapa yang hilang setelah berhenti.

**Cara menguji di strategi sendiri:**
- Tulis **1 halaman edge thesis + kill criteria** sebelum live.
- Tetapkan indikator leading (bukan hanya P&L): spread, volume, fill rate, slippage, kompetitor, regime macro.
- Setelah live, jalankan tes decay (rolling Sharpe, CUSUM, structural break) dan bandingkan dengan ekspektasi backtest.
- Jika alasan hilang: matikan, jangan average down; simpan data untuk post-mortem.

---

### 3.7 Pelajaran 7 — Tambahkan yang belum dimiliki: diversifikasi & kapasitas (12:29–13:49)

**Klaim inti:**
- Klien dengan portofolio multi-juta dollar sudah punya banyak strategi yang bergerak dengan stock market/trend following; ia minta sesuatu yang bergerak **berbeda**.
- Dua strategi yang kehilangan di hari yang sama = sebenarnya satu strategi dengan ukuran 2x. Jika tidak bergerak bersama dan uang dibagi 50/50, ayunan (volatilitas) turun **~29%** dengan return yang sama.
- Harga dari diversifikasi: harus masuk ke **pasar lebih kecil**; di sana lebih banyak peluang kurang berkorelasi, tetapi kapasitas terbatas.
- Klien menjalankan ~$1 juta; jika masuk sekaligus, harga bergerak melawan; **masuk dan keluar posisi** adalah bagian besar dari pekerjaan.
- Sebelum menambah strategi baru, letakkan di samping strategi lama dan cek korelasi; jika keduanya rugi di hari yang sama, Anda tidak menambah apa pun.

**Verifikasi matematis:**
- Dua strategi, vol sama σ, korelasi ρ, bobot 50/50: σ_p = σ√((1+ρ)/2). Pengurangan = 1 − √((1+ρ)/2).
- ρ = 0 → **29,29%** ✅ (klaim video benar untuk kasus ini).
- ρ = 0,25 → 20,94%; ρ = 0,5 → 13,40%; ρ = 0,75 → 6,46%; ρ = 1 → 0%; ρ = −0,5 → 50%.
- Syarat: vol sama, korelasi konstan, tanpa biaya, rebalancing kontinu, expected return sama. Dalam praktik, korelasi berubah (terutama saat krisis), tail dependence, dan biaya rebalancing mengurangi manfaat.

**Deep dive:**
- **Ukur korelasi dengan benar**: korelasi return harian P&L (bukan harga), rolling 60/120/250 hari, stress period (2008, 2020, 2022, crash crypto), dan tail dependence. Dua strategi bisa berkorelasi rendah di hari normal tapi berkorelasi 1 saat panic.
- **Hidden common factor**: likuiditas, suku bunga, risk-on/risk-off, funding, stablecoin, beta pasar. "Pasar kecil" bukan jaminan tidak berkorelasi.
- **Alokasi**: 50/50 bobot modal bukan berarti 50/50 risiko. Gunakan risk contribution/vol targeting; strategi dengan Sharpe lebih rendah tapi korelasi rendah bisa menaikkan Sharpe portofolio.
- **Kapasitas**: market impact kira-kira mengikuti *square-root law*; batasi partisipasi terhadap ADV; hitung spread, slippage, waktu keluar, crowding. Pasar kecil bisa memiliki kapasitas $1 juta atau kurang; pasar futures jauh lebih besar.
- **Eksekusi**: VWAP/TWAP, limit vs market, dark pool, inventory, timing. "Getting in and out" adalah bagian dari edge, bukan detail.
- **Nuansa**: klaim "29%" adalah ilustrasi terbaik (ρ=0), bukan hasil pengukuran klien. Klien dengan portofolio jutaan dollar juga punya keunggulan akses dan biaya yang tidak dimiliki trader ritel.

**Cara menguji di strategi sendiri:**
- Buat matriks korelasi P&L harian antar-strategi; rolling dan stress.
- Hitung kontribusi risiko; pertimbangkan risk parity/vol targeting.
- Estimasi kapasitas: ADV, partisipasi maksimum, slippage vs ukuran order, waktu exit.
- Tambah strategi hanya jika **marginal Sharpe portofolio** naik setelah biaya dan korelasi stress.

---

## 4. Tabel verifikasi semua klaim angka

| # | Klaim | Timestamp | Bukti di video | Cek independen | Verdict |
|---|---|---|---|---|---|
| 1 | 10 filter = 1.024 versi | 1:12 | Hitungan | 2^10 = 1.024 | ✅ Benar |
| 2 | 20 filter = >1 juta versi | 1:40 | Hitungan | 2^20 = 1.048.576 | ✅ Benar |
| 3 | ~56 dari 1.024 strategi koin menunjukkan ≥80% WR dari 10 trade | 1:30 | Hitungan | 56/1024 = 5,46875% → 56,0 | ✅ Benar persis |
| 4 | 8 menang dari 10 → true WR 44%–97% | 9:53 | "could be anywhere from 44% to 97%" | Clopper-Pearson 95% CI = 44,39%–97,48% | ✅ Benar (dibulatkan) |
| 5 | Dua strategi uncorrelated 50/50 → ayunan 29% lebih kecil | 12:47 | Ilustrasi | 1−√0,5 = 29,29% (ρ=0, vol sama) | ✅ Benar dengan asumsi |
| 6 | BTC 50-day MA: $10 rb (2017) → ~$672 rb vs B&H ~$174 rb | 4:25 | Tidak ada tanggal/biaya | Cocok dengan Okt 2017 → ~Mei 2026 + fee ~0,03–0,1%/switch + lag; sampai 29 Des 2026 B&H hanya ~$109 rb | ⚠️ Arah benar; angka period-dependent, tidak reproducible persis |
| 7 | BTC 50-day MA pernah −64% ($10 rb → $3.600) | 5:35 | Chart | Reproduksi: −57,4% s/d −62,5% | ✅ Konsisten (selisih kecil karena periode/data) |
| 8 | ~1 dari 4 trade BTC profit | 5:35 | Chart | Same-close: 25,6–26,9%; lag: 33–35% | ✅ Konsisten (tergantung cara hitung trade) |
| 9 | AQR trend following sejak 1880, konsisten profit 110 tahun | 5:07 | Menyebut AQR | Paper 2017: 1880–2016, 67 pasar, positif tiap dekade; abstrak AQR memakai "110 years" | ✅ Sumber cocok |
| 10 | "Still more than doubled since start of 2022" | 5:20 | Tanpa sumber | Tidak ada di paper 2017; tidak disebut indeks/fund | ⚠️ Tidak terverifikasi |
| 11 | Backtest $1,6 juta/tahun, max DD $650 | 0:08, 8:06 | Video sendiri membongkar: Heikin Ashi, 4 bulan data, ganti setting | Tidak ada data; secara statistik sangat tidak masuk akal (winner >$10k vs DD $650) | ❌ Ditolak video sendiri; bukan klaim valid |
| 12 | Klien Jason 45% → 55% WR, lalu +100%/tahun | 2:42–4:25 | Anekdot | Tidak ada track record; video bilang "not normal" | ⚠️ Tidak terverifikasi |
| 13 | Walk-forward klien 60% → 22% WR; 7 trade/bln vs 100 trade/2 bln | 6:49–7:37 | Anekdot | Tidak ada data | ⚠️ Tidak terverifikasi (mekanisme masuk akal) |
| 14 | Meme coin market making spread $1,10/$1,00, 4–5 bulan profit lalu berhenti | 10:57–11:50 | Anekdot | Tidak ada data | ⚠️ Tidak terverifikasi |
| 15 | "400+ algos", ">$500k uang sendiri", "hedge funds/family funds membayar" | 0:00–0:40 | Klaim lisan | Tidak ada audit/track record | ⚠️ Tidak terverifikasi |

---

## 5. Reproduksi 50-day MA Bitcoin: metodologi & hasil

**Aturan yang direplikasi:**
- Universe: BTC-USD spot, daily close.
- Sinyal: `close > SMA50` → long; selain itu cash (tanpa short, tanpa leverage).
- Dua mode eksekusi:
  - `same_close`: sinyal dan posisi dihitung dari close hari yang sama (sedikit idealis; mengasumsikan Anda bisa mengeksekusi di close setelah tahu close).
  - `lag`: sinyal dari close hari sebelumnya; return dihitung dari close berikutnya ke close berikutnya (lebih realistis).
- Fee: 0%, 0,05%, 0,1%, 0,2% per switch posisi.
- Data: Yahoo Finance BTC-USD daily, 2016-06-01 s/d 2026-12-30 (3.866 baris). Harga close apa adanya dari Yahoo.
- Tidak dimodelkan: spread, slippage, funding, pajak, risiko exchange, leverage/likuidasi.

**Tabel hasil kunci:**

| Periode | Asumsi | Strategi | Buy & Hold | Max DD | Trade | Win rate |
|---|---|---:|---:|---:|---:|---:|
| 2017-01-01 → 2026-12-29 | same close, fee 0 | $2.306.174 (230,6x) | $481.137 (48,1x) | −57,4% | 93 | 26,9% |
| 2017-01-01 → 2026-12-29 | lag, fee 0,1% | $1.644.303 (164,4x) | $481.137 (48,1x) | −62,5% | 93 | 35,5% |
| 2017-08-01 → 2026-12-29 | lag, fee 0,1% | $933.808 (93,4x) | $176.705 (17,7x) | −62,5% | 88 | 34,1% |
| 2017-10-01 → 2026-05-01 | same close, fee 0 | $958.060 (95,8x) | $177.529 (17,8x) | −57,4% | 81 | 25,9% |
| 2017-10-01 → 2026-05-01 | lag, fee 0 | $702.975 (70,3x) | $177.529 (17,8x) | −61,5% | 81 | 34,6% |
| 2017-10-01 → 2026-05-01 | lag, fee 0,05% | $648.591 (64,9x) | $177.529 (17,8x) | −62,0% | 81 | 34,6% |
| 2017-10-01 → 2026-05-01 | lag, fee 0,1% | $598.389 (59,8x) | $177.529 (17,8x) | −62,5% | 81 | 34,6% |
| 2017-10-01 → 2026-12-29 | same close, fee 0 | $1.104.366 (110,4x) | $109.073 (10,9x) | −57,4% | 86 | 25,6% |
| 2017-10-01 → 2026-12-29 | lag, fee 0,1% | $667.417 (66,7x) | $109.073 (10,9x) | −62,5% | 86 | 33,7% |

**Interpretasi:**
1. **Arah klaim terverifikasi**: strategi 50-day MA jauh mengalahkan buy & hold pada periode ini; drawdown dan win rate konsisten dengan yang diceritakan.
2. **Angka $672k/$174k cocok dengan periode yang berakhir sekitar Mei 2026**, bukan tanggal upload (29 Des 2026). Pada Mei 2026 BTC ~$78k; dari Okt 2017 (~$4,4k) B&H = 17,8x = $177,5k. Dengan fee ~0,03–0,1% per switch dan eksekusi lag, hasil strategi berada di sekitar $600–670k.
3. **Jika dihitung sampai 29 Des 2026**, B&H tinggal ~$109k (BTC ~$48k), sedangkan strategi ~$0,67M–$1,1M tergantung biaya/eksekusi. Video tidak menyebut tanggal pasti, sehingga klaim tidak bisa direproduksi persis.
4. **Start date sangat material**: mulai Jan 2017 memberi 164x–231x; mulai Okt 2017 memberi 60x–110x. Memilih "2017" tanpa tanggal adalah ambiguity besar.
5. **Biaya kecil tapi penting**: 0,1% per switch menggerus ~15–17% hasil akhir selama 9 tahun (161–186 switch). Slippage dan spread nyata bisa lebih besar, terutama saat volatil.

---

## 6. Review kritis

### 6.1 Kekuatan

- **Kerangka benar dan actionable**: hypothesis-first, backtest as falsification, code-as-spec, sample size, edge decay, diversification, capacity — semuanya sejalan dengan literatur kuantitatif dan praktik baik.
- **Matematika inti akurat**: 1.024/1.048.576, 56/1.024, CI 44–97%, 29% vol reduction — semuanya terverifikasi.
- **Contoh konkret dan mudah diingat**: Heikin Ashi (harga sintetis), walk-forward manual 60%→22%, 8 dari 10, spread meme coin, dua strategi uncorrelated.
- **Jujur di beberapa titik**: mengakui 100%/tahun tidak normal; mengakui kompleksitas kadang diperlukan; disclaimer di deskripsi menyatakan hasil klien tidak tipikal dan backtest BTC adalah satu koin yang naik banyak.
- **Fokus pada proses, bukan sinyal**: tidak menjual "strategi rahasia"; menekankan cara berpikir.
- **Kualitas produksi tinggi**: ritme cepat, visual, angka spesifik, chapter jelas.

### 6.2 Kelemahan & red flags

1. **Judul "I Tested 400 Trading Algos, Here's What Made Them Win" menjanjikan studi komparatif, tetapi isinya anekdot.** Tidak ada dataset 400 algo, definisi "win", base rate, periode, biaya, atau kelompok pembanding (algo yang gagal). Ini adalah **survivorship bias di level pelajaran**: memilih algo/klien yang berhasil lalu mencari kesamaan tanpa memeriksa apakah algo yang gagal juga punya kesamaan itu. "7 hal yang membuat mereka menang" adalah hipotesis, bukan temuan kausal.
2. **Bukti performa tidak teraudit**: "400+ algos", ">$500 rb uang sendiri", "10 algo live", "hedge funds/family funds membayar saya", "klien +100%/tahun" — semuanya klaim lisan tanpa track record, statement, atau verifikasi independen.
3. **Anekdot dipilih untuk mendukung narasi**: Jason (sukses), klien $1,6 juta (ditangkap kesalahannya), klien walk-forward (ditangkap), hedge fund meme coin (profit lalu mati). Tidak ada contoh algo yang mengikuti ketujuh prinsip tetapi tetap gagal, atau algo yang melanggar prinsip tetapi berhasil karena keberuntungan.
4. **Angka period-dependent dan ambigu**: BTC 50-day MA tidak menyebut tanggal mulai/selesai, biaya, atau cara eksekusi; angka $672k/$174k cocok dengan periode yang berakhir ~Mei 2026, bukan tanggal upload. AQR "more than doubled since 2022" tanpa sumber. "110 years" dari abstrak AQR, data riil 137 tahun.
5. **Konflik kepentingan & funnel**: video adalah konten pemasaran untuk workshop $5 (2 Januari 2027), mentorship Crypto Momentum Group (aplikasi, tier Core/Pro), dan afiliasi broker Clear Street. Halaman workshop menyatakan **rekaman hanya diberikan jika peserta menyelesaikan sign-up termasuk membuka akun Clear Street melalui link kreator**. Ini bukan otomatis buruk (ada disclosure di deskripsi), tetapi audiens perlu menimbang motifnya. Nama channel "Unbiased Trading" ironis untuk konten yang bermuara pada penjualan.
6. **Topik penting yang hilang**:
   - biaya transaksi, slippage, pajak, funding, dan dampaknya di contoh;
   - position sizing, leverage, risiko kebangkrutan, dan psikologi drawdown;
   - koreksi multiple testing (deflated Sharpe, PBO, Bonferroni, Harvey–Liu–Zhu t>3);
   - bias backtest engine: survivorship, delisting, look-ahead, timestamp, corporate action, borrow/short, data quality, urutan intrabar, asumsi fill;
   - kapasitas kuantitatif dan crowding;
   - risiko legal/etik (small-cap filing, market making meme coin, insider/tipping);
   - risiko exchange/custodian crypto;
   - perbedaan risk premium vs inefficiency dalam praktik (banyak edge campuran);
   - cara mengukur statistical significance antara 45% dan 55% (dengan n yang disebutkan, belum tentu signifikan).
7. **Penyederhanaan berlebihan**:
   - "If everyone knows it, it's gone" — tidak selalu; risk premium dan *limits to arbitrage* bisa membuatnya bertahan.
   - "Simple is better" — cenderung benar, tetapi bukan hukum; strategi kompleks dengan infrastruktur bisa berhasil.
   - "29% smaller swings" — hanya untuk ρ=0, vol sama, tanpa biaya.
   - "Risk premium = uang di jalan raya" — bagus sebagai metafora, tapi bisa dipakai untuk membenarkan drawdown yang sebenarnya tanda thesis rusak.
8. **Walk-forward yang diceritakan bukan walk-forward sejati**: ini manual review dengan hindsight; istilah "walk forward" dipakai longgar.

### 6.3 Skor

| Aspek | Skor | Alasan |
|---|---|---|
| Kejelasan edukasi | 9/10 | Analogi kuat, contoh konkret, ritme cepat |
| Akurasi konsep & matematika | 8,5/10 | Inti benar; beberapa penyederhanaan & istilah longgar |
| Bukti & verifikasi klaim | 4/10 | Anekdot, tanpa dataset/track record; angka period-dependent |
| Independensi / konflik kepentingan | 3/10 | Funnel workshop, mentorship, afiliasi broker |
| Kegunaan praktis | 8/10 | Kerangka 7 pertanyaan sangat berguna sebagai checklist |
| **Sebagai edukasi** | **8/10** | Layak ditonton dan dibagikan ke trader algo |
| **Sebagai bukti profitabilitas kreator** | **3/10** | Tidak ada bukti teraudit |

---

## 7. Kerangka kerja: 7 pertanyaan untuk strategi Anda sendiri

Checklist yang bisa dipakai sebelum strategi dianggap layak live:

1. **Sederhana?** Berapa kondisi/filter? Apakah setiap filter punya alasan yang bisa dijelaskan tanpa melihat backtest? Apa hasil ablation OOS jika filter dihapus?
2. **Alasan ekonomi?** Lengkapi: "Kami mendapat ___ karena ___ menghadapi ___ dan membayar ___; thesis gagal jika ___." Siapa counterparty-nya? Apa constraint-nya? Apa proxy yang bisa diukur?
3. **Harga yang dibayar?** Berapa max DD, panjang underwater, win rate, tail loss, dan tahun-tahun buruk yang harus ditoleransi? Apakah sizing mampu bertahan? Ini risk premium atau inefficiency?
4. **Tes jujur?** Apakah aturan sudah jadi kode deterministik? Apakah komputer mengambil semua trade? Apakah data mentah (bukan Heikin Ashi/sintetis)? Apakah biaya, slippage, spread, dan urutan intrabar dimodelkan? Apakah trade log bisa direkonsiliasi?
5. **Cukup sampel?** Berapa n trade? Berapa CI win rate? Apakah hasil konsisten di beberapa rezim? Apakah ada OOS/holdout? Berapa banyak varian yang sudah dicoba (deflated Sharpe/PBO)?
6. **Kriteria mati?** Apa indikator leading bahwa alasan sudah hilang? Apa ambang dan durasinya? Siapa yang mematikan, kapan? Apakah ada monitoring otomatis?
7. **Diversifikasi & kapasitas?** Bagaimana korelasi P&L dengan strategi lain (normal & stress)? Berapa kontribusi risiko? Berapa kapasitas sebelum slippage merusak edge? Apakah marginal Sharpe portofolio naik setelah biaya?

**Aturan tambahan:**
- Jangan promosikan strategi dari <100 trade tanpa OOS dan CI.
- Jangan pakai satu angka win rate; laporkan expectancy, PF, DD, dan distribusi.
- Jangan menambah filter/parameter tanpa pre-registrasi dan koreksi multiple testing.
- Jangan menyamakan drawdown dengan "risk premium"; tulis bukti mana yang membedakan.

---

## 8. Relevansi untuk qTV / Hermes (opsional, konteks pemilik repo)

Ini bukan nasihat trading dan tidak mengubah setting/flag qTV. Video ini bisa dipakai sebagai checklist riset untuk Hermes/qTV:

| Pelajaran video | Praktik qTV/Hermes yang sejalan | Yang bisa ditambah |
|---|---|---|
| 1. Sederhanakan | Batasi filter; satu thesis per bot; default OFF | Laporan ablation per filter; hitung jumlah varian yang dicoba; deflated Sharpe/PBO |
| 2. Alasan dulu | Hypothesis registry; riset sebelum backtest | Field wajib "who pays / constraint / failure mode" di setiap hipotesis |
| 3. Risk premium vs inefficiency | Pemisahan strategi berdasarkan sumber edge; REAL LOCKED & shadow | Tag risk-premium/inefficiency; anggaran drawdown; review berkala apakah premium masih ada |
| 4. Tes jujur | Replay event-driven; shadow/paper; audit log | Pastikan data mentah (bukan candle sintetis) untuk fill; next-bar execution; audit slippage/fee; rekonsiliasi trade log |
| 5. Sampel cukup | Gate berbasis bukti; tidak promosi dari sampel kecil | Minimum n + CI + bootstrap + regime breakdown + PBO sebelum promosi |
| 6. Edge decay | Shadow mode; monitoring; kill switch | Dashboard indikator leading (spread, fill, slippage, rolling Sharpe) dan kriteria kill ex-ante |
| 7. Diversifikasi & kapasitas | Portofolio bot; batas risiko | Matriks korelasi P&L harian; risk contribution; batas kapasitas/ADV; model market impact |

**Poin penting:** video ini mendukung prinsip yang sudah dipegang qTV — jangan percaya backtest kecil, jangan aktifkan REAL tanpa bukti, jangan mengubah parameter tanpa persetujuan. Tidak ada di video yang membenarkan pelonggaran guardrail; sebaliknya, banyak contoh di video adalah alasan mengapa guardrail itu ada.

---

## 9. Prompt siap pakai untuk ChatGPT

Tempel prompt ini bersama `ANALISIS_REVIEW.md`, `metadata.json`, transkrip, dan folder `verification/`:

> Kamu adalah analis kuantitatif dan reviewer kritis. Baca `ANALISIS_REVIEW.md`, `metadata.json`, `transcripts/in9mN9rXdk.transcript.md`, dan `verification/verification_summary.md`.
> 1. Verifikasi apakah ringkasan dan review sesuai transkrip; tandai klaim yang tidak didukung transkrip atau salah baca auto-caption.
> 2. Buat tabel semua klaim angka di video: timestamp, klaim, bukti di video, hasil cek independen, verdict.
> 3. Jelaskan ulang tujuh pelajaran dengan bahasa sederhana dan beri satu contoh cara mengujinya di strategi saya sendiri.
> 4. Periksa ulang matematika: 2^10, 56/1024, CI 8/10, pengurangan volatilitas 29%, dan reproduksi 50-day MA Bitcoin. Sebutkan asumsi yang membuat angka itu benar/tidak.
> 5. Identifikasi bias, logical fallacy, konflik kepentingan, dan topik yang hilang dari video.
> 6. Rancang checklist 7 pertanyaan yang bisa saya pakai sebelum strategi dianggap layak live, lengkap dengan metrik dan ambang yang disarankan.
> 7. Pisahkan fakta yang terverifikasi, klaim yang belum terverifikasi, dan opini kreator.
> Jawab dalam Bahasa Indonesia, gunakan kutipan timestamp dari transkrip sebagai bukti.

---

## 10. Isi paket & metodologi

```
README.md                                  — indeks & ringkasan singkat
ANALISIS_REVIEW.md                         — dokumen ini
metadata.json                              — metadata video, chapter, metrik snapshot
transcripts/in9mN9rXdk.transcript.md       — transkrip timestamped + metadata
transcripts/in9mN9rXdk.transcript.txt      — transkrip teks polos untuk ChatGPT/LLM
raw_vtt/in9mN9rXdk.en.vtt                  — subtitle auto (direkonstruksi dari snippet API)
verification/verify_claims.py              — skrip verifikasi angka & backtest BTC
verification/verification_results.json     — hasil mentah verifikasi
verification/verification_summary.md       — ringkasan hasil verifikasi
verification/btc_yahoo_daily.csv           — data BTC-USD daily (Yahoo Finance, snapshot)
unbiasedtrading-400algos-analysis-2026-12-30.zip — arsip paket ini
```

**Metodologi:**
- Transkrip diambil dari subtitle otomatis YouTube via `youtube-transcript-api` (510 snippet) pada 30 Des 2026; duplikasi rolling dibersihkan; timestamp menandai awal paragraf.
- Metadata dan metrik diambil dari halaman video/yt-dlp pada 30 Des 2026.
- Verifikasi matematika dihitung ulang di `verification/verify_claims.py` (Python standard library; tanpa dependensi eksternal).
- Data BTC dari Yahoo Finance chart API (`BTC-USD`, interval 1d) disimpan sebagai `btc_yahoo_daily.csv`; backtest adalah long-only spot 50-day SMA tanpa leverage; fee per switch; dua mode eksekusi (same-close dan lag 1 hari).
- Sumber eksternal yang dicek: halaman AQR untuk paper Hurst–Ooi–Pedersen (2017); abstrak paper; arsip kutipan Jim Simons; halaman workshop `2027webinar.unbiasedtrading.info` dan `cryptomomentumgroup.com` (diakses 30 Des 2026).

**Batasan:**
- Transkrip auto-caption bisa salah dengar istilah teknis.
- Klaim kreator tentang 400+ algo, hasil klien, dan track record tidak dapat diverifikasi tanpa data/audit.
- Reproduksi BTC memakai satu vendor data dan asumsi eksekusi sederhana; hasil bisa berbeda dengan data/engine lain.
- Analisis ini untuk edukasi/riset, bukan nasihat investasi. Hak konten video tetap milik kreator aslinya.
