# Materi Presentasi (PPT) — Boboiboy Solar (SolarSim)

Dokumen ini berisi kerangka slide per slide yang siap disalin ke PowerPoint / Google Slides / Canva untuk mempresentasikan project **Boboiboy Solar (SolarSim)**.

---

## Slide 1 — Judul
**Judul:** Boboiboy Solar (SolarSim): Platform Perancangan & Simulasi Solar PV On-Grid Residensial  
**Subjudul:** Perencanaan Teknis, Analisis Finansial, dan Simulasi Aliran Daya Berbasis Web  
**Isi Slide:**
- Nama Tim / Penyusun: `[Isi Nama / Kelompok]`
- Mata Kuliah / Instansi: `[Isi Nama Instansi / Program]`
- Teknologi Utama: Python • Streamlit • Pandas • Pandapower

**Catatan Pembicara:**  
Perkenalkan aplikasi **Boboiboy Solar**, sebuah aplikasi web interaktif untuk membantu pengguna merancang sistem PLTS (Solar PV) rumahan, menghitung estimasi biaya dan produksi energi, serta memvalidasi kondisi kelistrikan melalui simulasi aliran daya.

---

## Slide 2 — Latar Belakang Masalah
**Judul:** Mengapa Perencanaan PLTS Rumahan Masih Menantang?  
**Poin Slide:**
- Pemilihan komponen (panel surya, inverter, baterai) sering tidak seimbang (misalnya rasio DC/AC berlebih atau kurang).
- Sulit memperkirakan **produksi energi harian/tahunan** dan **waktu balik modal (*payback period*)** secara cepat.
- Simulasi teknis aliran daya listrik (*load flow*) umumnya membutuhkan perangkat lunak khusus yang rumit bagi pengguna umum.

**Saran Visual:** Ikon masalah (komponen tidak cocok, kalkulator biaya, grafik listrik PLN).

---

## Slide 3 — Solusi yang Ditawarkan
**Judul:** Solusi: Boboiboy Solar (SolarSim)  
**Poin Slide:**
- **1. Konfigurasi Interaktif:** Memilih katalog panel surya, inverter, baterai, dan komponen pendukung lengkap dengan validasi otomatis.
- **2. Perhitungan Energi & Biaya:** Menghitung estimasi produksi listrik (harian, bulanan, tahunan), penghematan tagihan PLN, dan *payback period*.
- **3. Simulasi Jaringan Listrik:** Memodelkan jaringan listrik rumah–PLN dan menjalankan simulasi *power flow* menggunakan **Pandapower** serta visualisasi topologi interaktif.

**Saran Visual:** Screenshot halaman Beranda (`app.py`) yang menampilkan 3 kartu fitur utama.

---

## Slide 4 — Arsitektur & Struktur Project
**Judul:** Arsitektur Sistem & Teknologi  
**Poin Slide:**
- **Frontend & UI (`app.py`, `pages/`, `components/`, `assets/`):** Dibangun dengan **Streamlit** dan styling CSS kustom (`assets/style.css`).
- **Katalog Data (`data/`):** Berbasis CSV (`solar_panels.csv`, `inverter.csv`, `battery.csv`, `supporting_components.csv`) sehingga mudah diperbarui.
- **Mesin Perhitungan & Simulasi (`simulation/`):**
  - `pv_calculation.py` → Estimasi produksi energi surya.
  - `cost_calculation.py` → Analisis penghematan & balik modal.
  - `grid_model.py` → Pemodelan bus, trafo, beban, PV, dan baterai di **Pandapower**.
  - `visualization.py` → Diagram topologi SVG interaktif & tabel hasil *load flow*.

**Saran Visual:** Bagan arsitektur sederhana atau diagram folder project.

---

## Slide 5 — Alur Kerja Aplikasi (*User Flow*)
**Judul:** Alur Kerja Pengguna di Aplikasi  
**Poin Slide:**
1. **Beranda (`app.py`):** Pengenalan platform → klik **"Mulai Merancang?"**.
2. **Konfigurasi (`pages/1_Konfigurasi.py`):** Input konsumsi harian → pilih panel surya, inverter, baterai, komponen pendukung → validasi otomatis → simpan ke `st.session_state`.
3. **Dasbor Simulasi (`pages/2_Dashboard.py`):** Atur parameter matahari & tarif → lihat produksi energi & finansial → jalankan simulasi Pandapower → analisis topologi & hasil *load flow*.

**Saran Visual:** Flowchart horizontal 3 langkah (Beranda → Konfigurasi → Dasbor Simulasi).

---

## Slide 6 — Fitur 1: Konfigurasi & Validasi Sistem
**Judul:** Konfigurasi Komponen & Validasi Otomatis  
**Poin Slide:**
- Input **konsumsi listrik harian (kWh/hari)**.
- Pemilihan komponen berbasis kartu produk (*Sebelumnya / Berikutnya*) dari file CSV.
- **Validasi Konfigurasi Otomatis:**
  - Mengecek kelengkapan panel surya dan inverter.
  - Mengecek **Rasio DC/AC** (optimal 100%–135%, peringatan jika > 135% atau < 70%).
  - Mengecek kecocokan kapasitas **baterai** terhadap kapasitas PV dan daya inverter.
- Ringkasan otomatis kapasitas (`kWp`, `kW`, `kWh`) dan **Estimasi Biaya Total**.

**Saran Visual:** Screenshot halaman `1_Konfigurasi.py` bagian kartu produk dan hasil validasi.

---

## Slide 7 — Fitur 2: Produksi Energi & Analisis Finansial
**Judul:** Estimasi Produksi Energi & Kelayakan Finansial  
**Poin Slide:**
- **Parameter Simulasi Dinamis:**
  - *Peak Sun Hours* (3,0 – 6,0 jam)
  - *Performance Ratio* (0,60 – 0,90)
  - Tarif Listrik PLN (`Rp/kWh`)
- **Output Energi:** Produksi harian (`kWh`), bulanan (`30 hari`), dan tahunan (`365 hari`).
- **Output Finansial:** Penghematan bulanan, penghematan tahunan, investasi awal, dan **Periode Balik Modal (tahun)**.

**Catatan Pembicara:**  
Tekankan bahwa pengguna dapat menggeser slider *Peak Sun Hours* atau *Performance Ratio* dan langsung melihat perubahan hasil produksi dan waktu balik modal secara *real-time*.

---

## Slide 8 — Fitur 3: Simulasi Aliran Daya & Topologi Interaktif
**Judul:** Simulasi Pandapower & Topologi Energi Interaktif  
**Poin Slide:**
- **Model Jaringan (`pandapower`):**
  - Bus Grid PLN (20 kV) ↔ Trafo Distribusi ↔ Bus Rumah Tangga (0,4 kV).
  - Memodelkan beban rumah, generator PV (`sgen`), dan penyimpanan baterai (`storage`).
- **Visualisasi Topologi SVG Animasi:**
  - Menampilkan aliran daya DC (kuning), AC ke beban (hijau), pengisian baterai (biru), dan suplai baterai (oranye).
- **Hasil Teknis Load Flow:**
  - Tegangan sistem (`V` dan `pu`), status **Surplus/Ekspor Daya** vs **Impor dari PLN**, serta detail tabel bus, trafo, dan kabel.

**Saran Visual:** Screenshot diagram topologi SVG dan metrik Hasil Aliran Daya pada `2_Dashboard.py`.

---

## Slide 9 — Contoh Interpretasi Hasil
**Judul:** Cara Membaca Hasil Simulasi (Energi vs Daya Sesaat)  
**Poin Slide:**
- **Produksi Harian (`kWh`):** Total energi yang terkumpul selama 1 hari penuh (memperhitungkan *Peak Sun Hours*).
- **Daya pada Topologi & Pandapower (`W` / `kW`):** Daya sesaat yang sedang mengalir pada satu titik waktu saat matahari terik.
- **Status Grid:**
  - *Surplus / Ekspor Daya*: Produksi PV melebihi beban rumah.
  - *Suplai dari Grid / PLN*: Kekurangan daya masih dipasok dari jaringan PLN.

**Catatan Pembicara:**  
Jelaskan singkat perbedaan `kWh` (akumulasi seharian) dan `W` (aliran sesaat) agar audiens tidak bingung saat melihat demo angka dasbor.

---

## Slide 10 — Keunggulan & Pengembangan Selanjutnya
**Judul:** Keunggulan Sistem & Rencana Pengembangan  
**Poin Slide:**
- **Keunggulan:**
  - Antarmuka ramah pengguna dan berbahasa Indonesia.
  - Katalog komponen mudah ditambah cukup lewat file CSV.
  - Menggabungkan aspek teknis (*power flow*) dan ekonomis (*payback period*) dalam satu aplikasi.
- **Potensi Pengembangan:**
  - Integrasi data iradiasi cuaca *real-time* berdasarkan lokasi geografis.
  - Simulasi profil beban dan produksi per jam (*time-series 24 jam*).
  - Ekspor laporan rancangan ke format PDF.

---

## Slide 11 — Penutup
**Judul:** Terima Kasih  
**Poin Slide:**
- **Boboiboy Solar (SolarSim)** — *Merancang Sistem Tenaga Surya Lebih Mudah, Terukur, dan Tervalidasi.*
- Sesi Demo Aplikasi & Tanya Jawab.
