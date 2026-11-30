# Process & Alur Kerja Project — Boboiboy Solar (SolarSim)

Dokumen ini menjelaskan alur kerja (*workflow*) dari setiap folder dan file yang ada di dalam project **Boboiboy Solar**, mulai dari halaman awal, proses konfigurasi komponen, perhitungan energi & biaya, hingga simulasi aliran daya (*power flow*).

---

## 1. Gambaran Umum Alur Kerja Aplikasi

Secara garis besar, aplikasi Streamlit ini berjalan dalam 3 tahap utama:

```mermaid
flowchart LR
    A["app.py (Beranda)"] -->|"Mulai Merancang"| B["pages/1_Konfigurasi.py"]
    B -->|"Baca katalog"| C["data/*.csv"]
    B -->|"Render kartu & ringkasan"| D["components/*.py"]
    B -->|"Simpan ke st.session_state"| E["pages/2_Dashboard.py"]
    E -->|"Hitung PV & Biaya"| F["simulation/calculations/*.py"]
    E -->|"Model & Simulasi Grid"| G["simulation/grid_model.py"]
    G -->|"Visualisasi SVG & Tabel"| H["simulation/visualization.py"]
```

1. **Beranda (`app.py`)**: Menampilkan pengenalan aplikasi dan mengarahkan pengguna ke halaman konfigurasi.
2. **Konfigurasi (`pages/1_Konfigurasi.py`)**: Pengguna menentukan konsumsi listrik harian serta memilih spesifikasi & jumlah komponen dari file CSV di folder `data/`, lalu memvalidasi konfigurasi sebelum disimpan ke `st.session_state`.
3. **Dasbor Simulasi (`pages/2_Dashboard.py`)**: Membaca konfigurasi dari `st.session_state`, menghitung estimasi produksi energi dan analisis finansial, lalu menjalankan simulasi jaringan listrik berbasis `pandapower` dan menampilkan visualisasinya.

---

## 2. Struktur Folder & Peran Tiap Direktori

| Folder / File | Peran Utama |
| :--- | :--- |
| `app.py` | *Entry point* aplikasi Streamlit (halaman Beranda). |
| `pages/` | Berisi halaman-halaman multi-page Streamlit (`1_Konfigurasi.py`, `2_Dashboard.py`). |
| `components/` | Komponen UI modular yang dapat dipakai ulang di berbagai halaman. |
| `simulation/` | Modul logika perhitungan energi, finansial, pemodelan jaringan `pandapower`, dan visualisasi hasil. |
| `data/` | Katalog data komponen dalam format CSV (panel surya, inverter, baterai, komponen pendukung). |
| `assets/` | Aset statis berupa stylesheet (`style.css`) dan gambar komponen (`images/`). |
| `requirements.txt` | Daftar dependensi Python yang dibutuhkan project. |
| `README.md` | Dokumentasi umum project. |
| `process.md` | Dokumentasi alur kerja folder dan file (dokumen ini). |

---

## 3. Alur Kerja Detail Per File

### A. Root Project
- **`app.py`**
  - Mengatur konfigurasi halaman (`st.set_page_config`) dengan judul `"Boboiboy Solar"` dan layout `wide`.
  - Memanggil `load_css()` untuk memuat `assets/style.css` dan `show_navbar()` dari `components/navbar.py`.
  - Menampilkan deskripsi aplikasi dan 3 kartu ringkasan fitur (**1. Konfigurasi**, **2. Perhitungan**, **3. Simulasi**).
  - Menyediakan tombol **"Mulai Merancang?"** yang memanggil `st.switch_page("pages/1_Konfigurasi.py")`.

- **`requirements.txt`**
  - Menyimpan daftar paket Python (seperti `streamlit`, `pandas`, `numpy`, `plotly`, dll.) untuk menyiapkan environment project.

---

### B. Folder `pages/`
- **`pages/1_Konfigurasi.py`**
  1. **Memuat aset & data**: Memanggil `load_css()`, `show_navbar()`, serta membaca `data/solar_panels.csv`, `data/inverter.csv`, `data/battery.csv` (dengan fallback `data/baterai.csv`), dan `data/supporting_components.csv`.
  2. **Input Konsumsi Listrik (01)**: Mengambil input `daily_consumption` (kWh/hari).
  3. **Pemilihan Komponen (02–05)**:
     - **02. Panel Surya**, **03. Inverter**, **04. Penyimpanan Baterai**, dan **05. Komponen Pendukung**.
     - Menggunakan tombol *Sebelumnya/Berikutnya* berbasis `st.session_state` (`panel_slide_idx`, `inverter_slide_idx`, `battery_slide_idx`, `support_slide_idx`) untuk menelusuri opsi di CSV.
     - Memvalidasi path/URL gambar melalui `get_valid_image()` dan merender kartu produk lewat `show_product_card()`.
     - Menghitung `panel_capacity` (kWp), `total_inverter_capacity` (kW), dan `total_battery_capacity` (kWh).
  4. **Ringkasan & Penyimpanan State (06)**:
     - Menghitung `total_cost` (panel + inverter + baterai; komponen pendukung bersifat opsional/tidak masuk total biaya).
     - Menampilkan ringkasan lewat `show_configuration_summary()`.
     - Menyimpan seluruh parameter dan objek komponen ke `st.session_state`.
  5. **Validasi Konfigurasi (07)**:
     - Memeriksa kelengkapan komponen utama (`panel_quantity` dan `inverter_quantity` > 0).
     - Mengecek rasio DC/AC (`panel_capacity / total_inverter_capacity`), batas arus SCC (jika `scc_max_ampere > 0`), serta rasio kapasitas baterai terhadap panel dan inverter.
  6. **Navigasi (08)**: Tombol kembali ke `app.py` atau lanjut ke `pages/2_Dashboard.py` (aktif jika `is_valid == True`).

- **`pages/2_Dashboard.py`**
  1. **Membaca Konfigurasi**: Mengambil `panel_capacity`, `total_inverter_capacity`, `daily_consumption`, `total_cost`, `panel_quantity`, `inverter_quantity`, `battery_capacity`, dan `battery_quantity` dari `st.session_state`. Jika belum lengkap, menampilkan peringatan dan tombol menuju `pages/1_Konfigurasi.py`.
  2. **Konfigurasi Sistem (01) & Parameter Simulasi (02)**: Menampilkan metrik sistem dan slider parameter simulasi (`Peak Sun Hours`, `Performance Ratio`, `Tarif Listrik`).
  3. **Produksi Energi (03) & Analisis Finansial (04)**:
     - Memanggil `calculate_pv_production()` untuk mendapatkan produksi harian, bulanan, dan tahunan (kWh).
     - Memanggil `calculate_financials()` untuk mendapatkan penghematan bulanan, penghematan tahunan, dan perkiraan *payback period* (tahun).
  4. **Simulasi Pandapower (05)**:
     - Saat tombol **"Jalankan Simulasi Aliran Daya"** ditekan, memanggil `create_grid_model()` dan `run_grid_simulation()` dari `simulation/grid_model.py`, lalu menyimpan `simulation_net` dan `simulation_results` ke `st.session_state`.
  5. **Visualisasi & Navigasi (06–08)**:
     - Jika `simulation_net` tersedia, menampilkan diagram topologi interaktif lewat `show_network_topology()` dan tabel/metrik hasil load flow lewat `show_simulation_results()`.
     - Menyediakan tombol kembali ke `pages/1_Konfigurasi.py` atau `app.py`.

---

### C. Folder `components/`
- **`components/navbar.py`**: Menyediakan `show_navbar()` untuk menampilkan header merek (`Boboiboy Solar`) dan subjudul di bagian atas setiap halaman.
- **`components/product_card.py`**: Menyediakan `show_product_card()` untuk menampilkan gambar komponen (dengan fallback ke placeholder jika file lokal tidak ditemukan), nama, deskripsi, merek, daya/kapasitas, harga, serta input jumlah (`st.number_input`).
- **`components/configuration_summary.py`**: Menyediakan `show_configuration_summary()` untuk menampilkan ringkasan kapasitas sistem, daftar komponen terpilih, dan estimasi biaya total pada halaman konfigurasi.

---

### D. Folder `simulation/`
- **`simulation/calculations/pv_calculation.py`**:
  - Berisi `calculate_pv_production(pv_capacity, peak_sun_hours, performance_ratio)` yang menghitung estimasi energi surya harian (`daily_kwh`), bulanan (`monthly_kwh`), dan tahunan (`annual_kwh`).
- **`simulation/calculations/cost_calculation.py`**:
  - Berisi `calculate_financials(total_cost, annual_kwh, tariff_per_kwh)` yang menghitung penghematan harian, bulanan, tahunan, serta lama balik modal (`payback_years`).
- **`simulation/grid_model.py`**:
  - `create_grid_model(...)`: Membangun model jaringan listrik menggunakan `pandapower` yang terdiri dari bus grid PLN (20 kV), bus rumah (0.4 kV), trafo distribusi, beban rumah tangga, generator PV (`sgen`), dan penyimpanan baterai (`storage` jika `battery_capacity > 0`).
  - `run_grid_simulation(net)`: Menjalankan `pp.runpp(net)` dan mengembalikan nilai tegangan bus (`bus_voltage_pu`), daya aktif (`active_power_mw`), daya reaktif (`reactive_power_mvar`), dan status konvergensi (`"Konvergen"` / `"Tidak Konvergen"`).
- **`simulation/visualization.py`**:
  - `show_network_topology(...)`: Merender visualisasi topologi dan animasi aliran energi interaktif (SVG/HTML) antara Panel Surya, SCC + Inverter (dengan tegangan nominal bus dari `net`), Beban Rumah, dan Baterai (status `Tidak Terpasang`, `Mengisi Daya`, `Menyuplai Beban`, atau `Siaga`).
  - `show_simulation_results(net)`: Menampilkan metrik utama hasil `pp.runpp` (*Tegangan Sistem*, *Surplus / Ekspor Daya* atau *Suplai dari Grid / PLN*, dan *Produksi Panel Surya*) serta expander **`🔍 Lihat Detail Teknis Load Flow (Pandapower)`** yang berisi tabel ringkasan bus, pembebanan trafo distribusi, dan pembebanan kabel.

---

### E. Folder `data/` dan `assets/`
- **`data/`**:
  - `solar_panels.csv`: Daftar opsi panel surya (nama, brand, deskripsi, daya Wp, harga, path gambar).
  - `inverter.csv`: Daftar opsi inverter (nama, brand, deskripsi, kapasitas W, harga, path gambar).
  - `battery.csv`: Daftar opsi baterai (nama, brand, deskripsi, kapasitas Wh, harga, path gambar).
  - `supporting_components.csv`: Daftar komponen pendukung (MCB, kabel, SPD, dll. beserta satuan `quantity_unit`).
- **`assets/`**:
  - `style.css`: Aturan CSS kustom untuk tampilan kartu, hover, dan navbar aplikasi Streamlit.
  - `images/`: Menyimpan gambar produk yang dikelompokkan dalam subfolder `solar_panels/`, `inverter/`, `baterai/`, dan `component_support/`.

---

## 4. Alur Pertukaran Data (`st.session_state`)

Data antar halaman dipertukarkan melalui `st.session_state` dengan kunci utama berikut:
- **Dari `1_Konfigurasi.py` ke `2_Dashboard.py`**:
  - `daily_consumption`, `panel_quantity`, `inverter_quantity`, `battery_quantity`, `supporting_components`
  - `panel_capacity`, `total_inverter_capacity`, `battery_capacity`, `total_cost`
  - `solar_panel`, `inverter`, `battery`
- **Di dalam `2_Dashboard.py`**:
  - `simulation_net` (objek jaringan `pandapowerNet`)
  - `simulation_results` (dictionary ringkasan hasil `run_grid_simulation`)
