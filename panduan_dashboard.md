# Panduan Penggunaan & Cara Membaca Konfigurasi serta Dasbor — SolarSim

Dokumen ini menjelaskan cara mengisi dan membaca halaman **Konfigurasi** (`pages/1_Konfigurasi.py`) serta cara membaca setiap bagian, angka, parameter, diagram topologi, dan tabel hasil simulasi pada halaman **Dasbor SolarSim** (`pages/2_Dashboard.py`).

---

# Bagian A: Panduan Halaman Konfigurasi (`pages/1_Konfigurasi.py`)

Halaman ini digunakan untuk merancang sistem Solar PV sebelum masuk ke simulasi.

## 01. Konsumsi Listrik
- Masukkan **Konsumsi listrik harian (kWh/hari)** sesuai kebutuhan listrik rumah tangga Anda (minimal `0.1 kWh/hari`, default `8.0 kWh/hari`).

## 02. Panel Surya
- Gunakan tombol **⬅️ Sebelumnya** dan **Berikutnya ➡️** untuk melihat pilihan merek dan tipe panel surya.
- Atur **Jumlah Panel** (default `10`).
- Di bawah kartu produk akan tampil **Total Kapasitas PV** dalam satuan `kWp` ($\text{daya panel (Wp)} \times \text{jumlah panel} / 1000$).

## 03. Inverter
- Gunakan tombol **⬅️ Sebelumnya** dan **Berikutnya ➡️** untuk memilih tipe inverter.
- Atur **Jumlah Inverter** (default `1`).
- Di bawah kartu produk akan tampil **Total Kapasitas Inverter** dalam satuan `kW` ($\text{kapasitas inverter (W)} \times \text{jumlah inverter} / 1000$).

## 04. Penyimpanan Baterai
- Gunakan tombol **⬅️ Sebelumnya** dan **Berikutnya ➡️** untuk memilih tipe baterai.
- Atur **Jumlah Baterai** (default `1`; isi `0` jika tidak menggunakan baterai).
- Di bawah kartu produk akan tampil **Total Kapasitas Baterai** dalam satuan `kWh` ($\text{kapasitas baterai (Wh)} \times \text{jumlah baterai} / 1000$).

## 05. Komponen Pendukung
- Gunakan tombol **⬅️ Sebelumnya** dan **Berikutnya ➡️** untuk menelusuri komponen proteksi/instalasi (seperti MCB, kabel, SPD, dll.).
- Atur jumlah sesuai satuan masing-masing (`0 = tidak dipilih`).
- Komponen ini bersifat opsional dan **tidak memengaruhi** perhitungan kapasitas maupun total biaya sistem.

## 06. Ringkasan Konfigurasi
Menampilkan rangkuman pilihan Anda secara langsung:
- **Metrik utama**: *Kapasitas PV* (`kWp`), *Kapasitas Inverter* (`kW`), *Kapasitas Baterai* (`kWh`), dan *Konsumsi Harian* (`kWh`).
- **Komponen Terpilih**: jumlah unit panel surya, inverter, baterai, serta daftar komponen pendukung opsional yang dipilih.
- **Estimasi Biaya Total**: total harga panel surya, inverter, dan baterai (belum termasuk komponen pendukung opsional).

## 07. Validasi Konfigurasi Sistem
Sistem otomatis memeriksa kecocokan komponen sebelum simulasi:
1. **Validasi Dasar**: Jumlah panel surya dan inverter harus `> 0`. Jika belum, muncul peringatan dan tombol lanjut ke dasbor dinonaktifkan.
2. **Rasio DC/AC (Panel Surya vs Inverter)**:
   - **> 135%**: Peringatan rasio terlalu tinggi (berpotensi *clipping* berlebih).
   - **> 100% s.d. 135%**: Info rasio optimal (*oversizing* wajar untuk memaksimalkan produksi).
   - **< 70%**: Peringatan rasio terlalu rendah (berisiko gagal mencapai tegangan *start-up* inverter).
3. **Validasi Baterai** *(jika kapasitas baterai > 0 kWh)*:
   - Memeriksa rasio kapasitas baterai terhadap kapasitas PV (`< 0.5` = terlalu kecil, `< 1.0` = info pengaturan batas arus cas).
   - Memeriksa kapasitas baterai terhadap daya inverter (`< kapasitas inverter` = peringatan risiko *over-discharge* saat beban penuh).
4. **Kesimpulan Akhir**:
   - **Hijau** (*Semua Pemeriksaan Konfigurasi Lolos!*): konfigurasi seimbang dan aman.
   - **Biru** (*Konfigurasi Dapat Digunakan dengan Catatan*): tetap bisa lanjut ke dasbor, namun perhatikan peringatan di atasnya.

## 08. Navigasi
- **⬅️ Kembali ke Beranda**: kembali ke halaman awal (`app.py`).
- **Lanjutkan ke Dasbor Simulasi 📊**: menuju halaman Dasbor (aktif apabila validasi dasar terpenuhi).

---

# Bagian B: Panduan Cara Membaca Dasbor (`pages/2_Dashboard.py`)

---

## Prasyarat Sebelum Membuka Dasbor

Dasbor mengambil data konfigurasi dari halaman **Konfigurasi** (`pages/1_Konfigurasi.py`) melalui `st.session_state`.
Jika kapasitas PV, kapasitas inverter, atau konsumsi harian masih `<= 0`, dasbor akan menampilkan peringatan *"Silakan lengkapi konfigurasi sistem Anda terlebih dahulu."* beserta tombol **Ke Halaman Konfigurasi**.

---

## 01. Konfigurasi Sistem

Bagian ini menampilkan ringkasan komponen yang sudah Anda pilih pada halaman konfigurasi:

| Metrik | Satuan | Cara Membaca |
| :--- | :--- | :--- |
| **Kapasitas PV** | `kWp` | Total daya puncak (*Watt-peak*) seluruh panel surya yang dipasang. |
| **Kapasitas Inverter** | `kW` | Total kapasitas daya keluaran AC dari inverter terpilih. |
| **Kapasitas Baterai** | `kWh` | Total kapasitas penyimpanan energi baterai (`0.00 kWh` jika tidak memilih baterai). |
| **Konsumsi Harian** | `kWh` | Kebutuhan listrik harian rumah tangga yang Anda masukkan. |

Di bawah 4 metrik tersebut terdapat ringkasan jumlah unit masing-masing komponen (*Panel surya*, *Inverter*, dan *Baterai*).

---

## 02. Parameter Simulasi

Anda dapat menyesuaikan 3 parameter untuk melihat pengaruhnya terhadap estimasi produksi energi dan penghematan biaya secara langsung:

1. **Jam Matahari Puncak (*Peak Sun Hours*)** (`3.0` – `6.0`, default `4.5`):
   Rata-rata jam penyinaran matahari efektif per hari di lokasi pemasangan. Semakin tinggi nilainya, semakin besar produksi energi surya.
2. **Rasio Performa (*Performance Ratio*)** (`0.60` – `0.90`, default `0.78`):
   Faktor efisiensi sistem secara keseluruhan setelah memperhitungkan rugi-rugi suhu, kabel, inverter, dan debu.
3. **Tarif Listrik (Rp/kWh)** (default `1444.70`):
   Tarif dasar listrik PLN per kWh yang digunakan untuk menghitung nilai penghematan finansial.

---

## 03. Produksi Energi Surya

Menampilkan estimasi energi listrik yang dihasilkan sistem PV berdasarkan parameter di Bagian 02:

- **Produksi Harian (`kWh`)**:
  $$\text{Produksi Harian} = \text{Kapasitas PV (kWp)} \times \text{Peak Sun Hours} \times \text{Performance Ratio}$$
- **Produksi Bulanan (`kWh`)**: $\text{Produksi Harian} \times 30$.
- **Produksi Tahunan (`kWh`)**: $\text{Produksi Harian} \times 365$.

> **Tips membaca:** Bandingkan **Produksi Harian** dengan **Konsumsi Harian** pada Bagian 01 untuk melihat apakah produksi panel surya sudah mencukupi kebutuhan listrik harian rumah.

---

## 04. Analisis Finansial

Menampilkan estimasi keuntungan ekonomi dari sistem PV:

- **Penghematan Bulanan (`Rp`)**: $\text{Penghematan Tahunan} / 12$.
- **Penghematan Tahunan (`Rp`)**: $\text{Produksi Tahunan (kWh)} \times \text{Tarif Listrik (Rp/kWh)}$.
- **Periode Balik Modal (`tahun`)**: $\text{Investasi Awal} / \text{Penghematan Tahunan}$. Menunjukkan perkiraan berapa tahun modal pembelian komponen kembali dari penghematan tagihan listrik (`N/A` jika penghematan tahunan = 0).
- **Investasi Awal (`Rp`)**: Total biaya panel surya, inverter, dan baterai dari halaman konfigurasi (belum termasuk komponen pendukung opsional).

> **Catatan:** Angka ini adalah estimasi teoretis dengan asumsi seluruh energi PV menggantikan listrik yang dibeli dari PLN. Nilai riil bergantung pada pola konsumsi mandiri (*self-consumption*) dan aturan ekspor listrik yang berlaku.

---

## 05. Simulasi Pandapower

Klik tombol **"Jalankan Simulasi Aliran Daya"** untuk membangun model jaringan listrik (`create_grid_model`) dan menjalankan perhitungan *steady-state power flow* (`run_grid_simulation` / `pp.runpp`).
Jika berhasil, Bagian **06** dan **07** akan muncul di bawahnya.

---

## 06. Topologi Jaringan

Menampilkan diagram interaktif aliran energi antar komponen utama:

### Blok Komponen
1. **PANEL SURYA**: Menampilkan daya keluaran PV saat ini (`W`) dan kondisi cuaca simulasi.
2. **SCC + INVERTER**: Menampilkan status tegangan AC (`<tegangan>V AC` atau `SIAGA`) serta daya keluaran SCC (`Keluaran SCC: ... W`).
3. **BEBAN RUMAH**: Menampilkan daya beban rumah tangga (`W`) dan status (`Menyala` / `Mati`).
4. **BATERAI (ESS)**: Menampilkan persentase daya baterai (*State of Charge*) dan status operasinya.

### Arti Warna & Animasi Aliran Kabel
- **Garis Kuning Bergerak** (Panel Surya → SCC + Inverter): Panel surya sedang memproduksi daya DC.
- **Garis Hijau Bergerak** (SCC + Inverter → Beban Rumah): Daya AC sedang disalurkan ke beban rumah.
- **Garis Biru Bergerak** (`Mengisi Daya` pada Baterai): Produksi daya lebih besar dari kebutuhan beban, sehingga kelebihan daya mengisi baterai.
- **Garis Oranye Bergerak Berbalik** (`Menyuplai Beban` pada Baterai): Daya dari PV/SCC lebih kecil dari kebutuhan beban, sehingga baterai ikut menyuplai beban.
- **Garis Abu-abu Statis** (`Siaga` atau `Tidak Terpasang`): Tidak ada aliran daya aktif pada jalur tersebut, atau baterai belum dipilih.

---

## 07. Hasil Simulasi

### 1. Metrik Utama
- **Tegangan Sistem (`V` dan `pu`)**:
  Menunjukkan tegangan aktual pada bus rumah tangga dalam satuan Volt (`V`) dan *per-unit* (`pu`). Nilai `pu` mendekati `1.000 pu` menandakan tegangan jaringan stabil dan normal.
- **Surplus / Ekspor Daya** vs **Suplai dari Grid / PLN (`kW`)**:
  - Jika muncul **Surplus / Ekspor Daya** (subjudul *Kelebihan Produksi PV*): produksi PV lebih besar daripada beban rumah, sehingga kelebihan daya diekspor ke jaringan PLN (`grid_kw < 0`).
  - Jika muncul **Suplai dari Grid / PLN** (subjudul *Impor Daya*): produksi PV belum menutupi seluruh beban rumah, sehingga kekurangan daya masih dipasok oleh PLN (`grid_kw >= 0`).
- **Produksi Panel Surya (`kW`)**:
  Total daya aktif yang disuntikkan oleh generator PV ke bus rumah tangga dalam simulasi.

### 2. Detail Teknis Load Flow (`🔍 Lihat Detail Teknis Load Flow (Pandapower)`)
Buka *expander* ini jika ingin melihat tabel teknis hasil `pp.runpp`:
- **Ringkasan Bus (Tegangan & Daya)**: Menampilkan `vm_pu`, `Tegangan (V)`, dan `Daya Aktif (kW)` untuk setiap bus (`PLN Grid Bus` dan `Residential AC Bus`).
- **Pembebanan Trafo Distribusi**: Menampilkan persentase beban trafo (`loading_percent`) dan rugi daya aktif (`Rugi Daya (kW)`).
- **Pembebanan Kabel** *(jika ada jalur kabel pada model)*: Menampilkan `loading_percent` dan rugi daya (`pl_mw`).
