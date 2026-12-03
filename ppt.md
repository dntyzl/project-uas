# Materi Presentasi (PPT) — Boboiboy Solar (SolarSim)

Dokumen ini disusun sesuai struktur presentasi proyek **Boboiboy Solar (SolarSim)** dari bagian **a** hingga **g**, siap disalin ke PowerPoint, Google Slides, atau Canva.

---

## a. Judul Proyek

### Slide 1 — Judul Proyek
**Judul:**  
**Boboiboy Solar (SolarSim): Platform Perancangan, Analisis Finansial, dan Simulasi Sistem Solar PV On-Grid Residensial Berbasis Web**

**Subjudul:**  
Aplikasi Interaktif untuk Konfigurasi Komponen PLTS, Validasi Teknis, Estimasi Balik Modal, dan Simulasi Aliran Daya (*Power Flow*)

**Teknologi Utama:**  
Python • Streamlit • Pandas • Pandapower

**Catatan Pembicara:**  
Perkenalkan aplikasi **Boboiboy Solar (SolarSim)**, sebuah platform web yang membantu pengguna merencanakan sistem PLTS (Solar PV) rumah tangga secara terukur—mulai dari memilih komponen, memvalidasi kesesuaian teknis, menghitung biaya dan penghematan, hingga menyimulasikan aliran daya listrik ke jaringan PLN.

---

## b. Identitas Kelompok

### Slide 2 — Identitas Kelompok & Pembagian Tugas
**Judul:** Anggota Kelompok & Pembagian Tugas

| No | Nama Lengkap | NIM | Pembagian Tugas |
| :--- | :--- | :--- | :--- |
| 1 | `[Isi Nama Lengkap 1]` | `[Isi NIM 1]` | **UI/UX, Styling & Komponen Bersama** (`app.py`, `assets/style.css`, `components/navbar.py`, `components/product_card.py`, `components/configuration_summary.py`) |
| 2 | `[Isi Nama Lengkap 2]` | `[Isi NIM 2]` | **Halaman Konfigurasi & Validasi Teknis** (`pages/1_Konfigurasi.py`, manajemen `st.session_state`, validasi rasio DC/AC, SCC, dan baterai) |
| 3 | `[Isi Nama Lengkap 3]` | `[Isi NIM 3]` | **Manajemen Data Katalog & Aset Produk** (`data/solar_panels.csv`, `data/inverter.csv`, `data/battery.csv`, `data/supporting_components.csv`, `assets/images/`) |
| 4 | `[Isi Nama Lengkap 4]` | `[Isi NIM 4]` | **Mesin Perhitungan & Pemodelan Jaringan Listrik** (`simulation/calculations/pv_calculation.py`, `simulation/calculations/cost_calculation.py`, `simulation/grid_model.py`) |
| 5 | `[Isi Nama Lengkap 5]` | `[Isi NIM 5]` | **Dasbor Simulasi & Visualisasi Interaktif** (`pages/2_Dashboard.py`, `simulation/visualization.py` — diagram topologi SVG & tabel hasil *load flow*) |

---

## c. Pendahuluan

### Slide 3 — Latar Belakang & Urgensi Topik
**Judul:** Latar Belakang & Urgensi Perencanaan PLTS Residensial
- **Latar Belakang:**
  - Transisi menuju energi terbarukan di sektor rumah tangga mendorong minat pemasangan Pembangkit Listrik Tenaga Surya (PLTS) *On-Grid*.
  - Perencanaan sistem PLTS memerlukan kecocokan teknis antara panel surya, inverter, SCC, dan baterai agar sistem aman dan efisien.
  - Simulasi kelistrikan (*load flow*) umumnya membutuhkan perangkat lunak teknik yang kompleks dan kurang ramah bagi pengguna umum.
- **Urgensi Topik:**
  - Kesalahan penentuan rasio DC/AC atau kapasitas baterai dapat menurunkan performa sistem, menyebabkan *clipping* daya, atau merusak komponen.
  - Calon pengguna membutuhkan alat bantu yang cepat untuk menilai kelayakan teknis sekaligus kelayakan ekonomi (*payback period*) sebelum melakukan investasi.

---

### Slide 4 — Perumusan Masalah
**Judul:** Perumusan Masalah
1. Bagaimana merancang antarmuka web yang memudahkan pengguna memilih komponen PLTS (panel surya, inverter, baterai, dan komponen pendukung) beserta validasi teknis otomatis?
2. Bagaimana menghitung estimasi produksi energi surya (harian, bulanan, tahunan), penghematan biaya listrik PLN, dan periode balik modal (*payback period*) secara dinamis?
3. Bagaimana memodelkan dan memvisualisasikan simulasi aliran daya (*power flow*) sistem PLTS *On-Grid* yang terhubung dengan jaringan PLN secara informatif?

---

## d. Flowchart / Diagram Alir

### Slide 5 — Flowchart Alur Logika Program
**Judul:** Diagram Alir (*Flowchart*) Logika Program

```mermaid
flowchart TD
    A["Mulai: Beranda (app.py)"] --> B["Klik 'Mulai Merancang?'"]
    B --> C["Halaman Konfigurasi (1_Konfigurasi.py)"]
    C --> D["Muat Data CSV: Panel, Inverter, Baterai, Pendukung"]
    D --> E["Input Konsumsi Harian & Pilih Jumlah Komponen"]
    E --> F{"Validasi Teknis:\nPanel > 0, Inverter > 0,\nRasio DC/AC, SCC, Baterai"}
    F -- "Tidak Valid (Error)" --> E
    F -- "Valid / Ada Peringatan" --> G["Simpan Konfigurasi ke st.session_state"]
    G --> H["Halaman Dasbor (2_Dashboard.py)"]
    H --> I["Atur Parameter: PSH, Performance Ratio, Tarif PLN"]
    I --> J["Hitung Produksi PV & Analisis Finansial"]
    J --> K["Klik 'Jalankan Simulasi Aliran Daya'"]
    K --> L["Buat Model Grid Pandapower & Jalankan pp.runpp(net)"]
    L --> M{"Konvergen?"}
    M -- "Tidak" --> N["Tampilkan Pesan Error Simulasi"]
    M -- "Ya" --> O["Tampilkan Topologi SVG & Hasil Load Flow"]
    O --> P["Selesai"]
```

**Saran Visual:** Gunakan diagram alir di atas (atau ekspor menjadi gambar) untuk menjelaskan transisi data antar halaman melalui `st.session_state`.

---

## e. Penjelasan Program

### Slide 6 — Library yang Digunakan
**Judul:** Library & Teknologi yang Digunakan
- **Streamlit (`streamlit` & `streamlit.components.v1`):** Framework utama untuk membangun antarmuka web multi-halaman, mengelola *state* antar halaman (`st.session_state`), serta merender komponen HTML/SVG kustom (`components.html`).
- **Pandas (`pandas`):** Membaca dan memproses katalog komponen dari file CSV (`pd.read_csv(..., comment="#")`) serta memformat tabel hasil simulasi *load flow*.
- **Pandapower (`pandapower`):** Library analisis sistem tenaga listrik untuk memodelkan jaringan *On-Grid* (bus PLN 20 kV, trafo distribusi, bus rumah 0,4 kV, beban, generator PV `sgen`, dan baterai `storage`) serta menjalankan perhitungan aliran daya (`pp.runpp`).
- **OS (`os`):** Modul bawaan Python untuk memeriksa keberadaan path file gambar lokal secara dinamis (`os.path.exists`).

---

### Slide 7 — Fungsi-Fungsi Utama
**Judul:** Fungsi-Fungsi Utama dalam Kode
- **Antarmuka & Komponen UI:**
  - `load_css()` & `show_navbar()` → Memuat styling dari `assets/style.css` dan menampilkan header aplikasi.
  - `show_product_card()` & `get_valid_image()` → Menampilkan kartu produk (gambar, merek, deskripsi, harga, input jumlah) beserta fallback gambar jika path tidak ditemukan.
  - `show_configuration_summary()` → Menampilkan ringkasan kapasitas sistem (`kWp`, `kW`, `kWh`) dan estimasi biaya total.
- **Perhitungan Energi & Finansial:**
  - `calculate_pv_production()` (`pv_calculation.py`) → Menghitung estimasi `daily_kwh`, `monthly_kwh`, dan `annual_kwh` berdasarkan kapasitas PV, *Peak Sun Hours*, dan *Performance Ratio*.
  - `calculate_financials()` (`cost_calculation.py`) → Menghitung penghematan harian/bulanan/tahunan (`Rupiah`) serta `payback_years` (periode balik modal).
- **Simulasi & Visualisasi Jaringan Listrik:**
  - `create_grid_model()` (`grid_model.py`) → Membentuk objek jaringan `pandapowerNet` lengkap dengan bus, trafo, grid eksternal PLN, beban rumah, `sgen` PV, dan `storage` baterai.
  - `run_grid_simulation()` (`grid_model.py`) → Menjalankan `pp.runpp(net)` dan mengembalikan `bus_voltage_pu`, `active_power_mw`, `reactive_power_mvar`, serta `grid_status`.
  - `show_network_topology()` & `show_simulation_results()` (`visualization.py`) → Merender diagram aliran energi SVG interaktif dan menampilkan metrik tegangan, ekspor/impor daya, serta tabel detail bus, trafo, dan kabel.

---

### Slide 8 — Alur Kerja Kode (*Code Workflow*)
**Judul:** Alur Kerja Kode dari Input hingga Simulasi
1. **Entry Point (`app.py`):** Fungsi `main()` memanggil `load_css()` dan `show_navbar()`, menampilkan ringkasan 3 fitur utama, lalu mengarahkan pengguna ke `pages/1_Konfigurasi.py` melalui `st.switch_page()`.
2. **Konfigurasi & Validasi (`pages/1_Konfigurasi.py`):**
   - Membaca data CSV dari folder `data/` menggunakan `pd.read_csv(..., comment="#")`.
   - Merender navigasi produk dan input jumlah melalui `show_product_card()`.
   - Menghitung total kapasitas & biaya, lalu memvalidasi rasio DC/AC (batas aman 70%–135%), kapasitas SCC, serta rasio baterai terhadap PV dan inverter.
   - Menyimpan seluruh hasil konfigurasi ke `st.session_state`.
3. **Dasbor & Simulasi (`pages/2_Dashboard.py`):**
   - Membaca konfigurasi dari `st.session_state` (jika belum lengkap, pengguna diarahkan kembali ke halaman konfigurasi).
   - Mengambil input parameter slider (*Peak Sun Hours*, *Performance Ratio*, tarif listrik PLN) lalu memanggil `calculate_pv_production()` dan `calculate_financials()`.
   - Saat tombol **"Jalankan Simulasi Aliran Daya"** ditekan: memanggil `create_grid_model()` → `run_grid_simulation()`, menyimpan `net` ke `st.session_state`, lalu merender `show_network_topology()` dan `show_simulation_results()`.

---

## f. Hasil dan Pembahasan

### Slide 9 — Hasil Output Program
**Judul:** Output Program yang Dihasilkan
1. **Output Halaman Konfigurasi (`1_Konfigurasi.py`):**
   - Ringkasan kapasitas terpasang: **Kapasitas PV (`kWp`)**, **Kapasitas Inverter (`kW`)**, **Kapasitas Baterai (`kWh`)**, dan **Konsumsi Harian (`kWh`)**.
   - Status validasi otomatis (*Lolos*, *Peringatan*, atau *Error*) beserta **Estimasi Biaya Total (`Rp`)**.
2. **Output Analisis Energi & Finansial (`2_Dashboard.py`):**
   - Estimasi **Produksi Harian, Bulanan (30 hari), dan Tahunan (365 hari)** dalam satuan `kWh`.
   - Estimasi **Penghematan Bulanan & Tahunan (`Rp`)**, **Investasi Awal (`Rp`)**, serta **Periode Balik Modal (`tahun`)**.
3. **Output Simulasi Aliran Daya & Topologi (`visualization.py`):**
   - **Diagram Topologi SVG Interaktif:** Menampilkan aliran daya dari Panel Surya (DC) → SCC/Inverter → Beban Rumah (AC) ↔ Baterai (ESS).
   - **Metrik Load Flow Pandapower:** Tegangan bus rumah (`V` dan `pu`), status **Surplus / Ekspor Daya** atau **Suplai dari Grid / PLN** (`kW`), produksi PV (`kW`), serta tabel detail bus, pembebanan trafo, dan rugi daya.

**Saran Visual:** Tampilkan screenshot halaman Konfigurasi (ringkasan & validasi) serta halaman Dasbor (diagram topologi SVG + metrik hasil Pandapower).

---

### Slide 10 — Pembahasan & Interpretasi Hasil
**Judul:** Pembahasan & Interpretasi Hasil Simulasi
- **Perbedaan Energi Harian (`kWh`) vs Daya Sesaat (`W` / `kW`):**
  - *Produksi Harian (`kWh`)* adalah akumulasi total energi dalam satu hari berdasarkan *Peak Sun Hours* dan *Performance Ratio*.
  - *Daya pada Topologi & Pandapower (`W` / `kW`)* merepresentasikan laju aliran daya sesaat pada kondisi operasi.
- **Interpretasi Status Grid PLN:**
  - Jika nilai daya grid bernilai negatif (`grid_kw < 0`), sistem mengalami **Surplus / Ekspor Daya** karena produksi PV melebihi beban rata-rata rumah.
  - Jika bernilai positif (`grid_kw >= 0`), rumah masih menerima **Suplai dari Grid / PLN** untuk menutupi kekurangan daya.
- **Validasi Rasio DC/AC & Tegangan Bus:**
  - Rasio DC/AC di kisaran `100%–135%` dinilai optimal untuk memaksimalkan produksi energi tanpa risiko *clipping* berlebih.
  - Tegangan bus rumah tangga di sekitar `0,4 kV` (~`400 V` / `1,0 pu`) menandakan kondisi jaringan stabil dan hasil simulasi konvergen.

---

## g. Simpulan

### Slide 11 — Simpulan & Pengembangan Lebih Lanjut
**Judul:** Simpulan & Rencana Pengembangan
- **Simpulan:**
  - Aplikasi **Boboiboy Solar (SolarSim)** berhasil mengintegrasikan proses konfigurasi komponen PLTS, validasi teknis otomatis, perhitungan energi dan kelayakan finansial, serta simulasi aliran daya berbasis **Pandapower** dalam satu platform web **Streamlit** yang interaktif.
  - Penggunaan katalog berbasis CSV membuat penambahan atau pembaruan komponen (panel surya, inverter, baterai, dan komponen pendukung) menjadi fleksibel tanpa mengubah kode inti.
  - Visualisasi topologi SVG dan penyajian metrik teknis membantu pengguna memahami kelayakan sistem baik dari sisi teknis kelistrikan maupun sisi ekonomi (*payback period*).
- **Kemungkinan Pengembangan Lebih Lanjut:**
  - Integrasi data iradiasi matahari dan cuaca *real-time* berdasarkan lokasi geografis pengguna.
  - Simulasi profil beban dan produksi energi berbasis deret waktu (*time-series* 24 jam) untuk analisis dinamika pengisian/pengosongan baterai yang lebih presisi.
  - Fitur ekspor laporan hasil rancangan dan simulasi ke format PDF.
