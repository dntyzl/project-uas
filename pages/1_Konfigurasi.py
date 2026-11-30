import os
import streamlit as st
import pandas as pd
from components.configuration_summary import show_configuration_summary
from components.navbar import show_navbar
from components.product_card import show_product_card

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Boboiboy Solar | Konfigurasi",
    layout="wide"
)

def get_valid_image(item: dict) -> str:
    img = item.get("image")
    if pd.isna(img) or str(img).strip() == "":
        return "https://placehold.co/500x300?text=Masukkan+Gambar+Disini"

    img_path = str(img).strip().replace("\\", "/")

    if img_path.startswith(("http://", "https://")):
        return img_path

    if os.path.exists(img_path):
        return img_path

    alt_path = img_path.removeprefix("pro2/")
    if os.path.exists(alt_path):
        return alt_path

    return "https://placehold.co/500x300?text=File+Gambar+Tidak+Ditemukan"

# LOAD STYLESHEET
def load_css():
    try:
        with open("assets/style.css", "r") as file:
            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        pass

# PRODUCT DATA
solar_panel_data = pd.read_csv("data/solar_panels.csv", comment="#")
inverter_data = pd.read_csv("data/inverter.csv", comment="#")
try:
    battery_data = pd.read_csv("data/battery.csv", comment="#")
except FileNotFoundError:
    battery_data = pd.read_csv("data/baterai.csv", comment="#")
supporting_data = pd.read_csv("data/supporting_components.csv", comment="#")

# PAGE CONTENT
def main():
    load_css()
    show_navbar()
    st.title("Konfigurasi Solar PV")
    st.caption("Konfigurasikan sistem energi surya On-Grid residensial Anda.")
    st.divider()

    # 01. KONSUMSI LISTRIK HARIAN
    st.subheader("01. Konsumsi Listrik")
    daily_consumption = st.number_input(
        "Konsumsi listrik harian (kWh/hari)",
        min_value=0.1,
        value=float(st.session_state.get("daily_consumption", 8.0)),
        step=0.5,
        key="input_daily_consumption"
    )
    st.divider()

    # 02. SOLAR PANEL
    st.subheader("02. Panel Surya")

    total_panel_types = len(solar_panel_data)
    if "panel_slide_idx" not in st.session_state:
        st.session_state["panel_slide_idx"] = 0

    if total_panel_types > 1:
        col_prev, col_indicator, col_next = st.columns([1, 4, 1])

        with col_prev:
            if st.button("⬅️ Sebelumnya", key="prev_panel", use_container_width=True):
                st.session_state["panel_slide_idx"] = (
                    st.session_state["panel_slide_idx"] - 1
                ) % total_panel_types

        with col_indicator:
            current_idx = st.session_state["panel_slide_idx"]
            st.markdown(
                f"<div style='text-align: center; padding-top: 6px; font-weight: 600;'>"
                f"Pilihan Panel Surya {current_idx + 1} dari {total_panel_types}</div>",
                unsafe_allow_html=True
            )

        with col_next:
            if st.button("Berikutnya ➡️", key="next_panel", use_container_width=True):
                st.session_state["panel_slide_idx"] = (
                    st.session_state["panel_slide_idx"] + 1
                ) % total_panel_types

    solar_panel = solar_panel_data.iloc[st.session_state["panel_slide_idx"]].to_dict()
    panel_image = get_valid_image(solar_panel)

    panel_quantity = show_product_card(
        name=solar_panel["name"],
        brand=solar_panel["brand"],
        description=solar_panel["description"],
        price=solar_panel["price"],
        image=panel_image,
        quantity_label="Jumlah Panel",
        default_quantity=int(st.session_state.get("panel_quantity", 10)),
        key=f"input_panel_quantity_{st.session_state['panel_slide_idx']}",
        power_label=f"Daya: {solar_panel['power']} Wp"
    ) or 0

    panel_capacity = (solar_panel["power"] * panel_quantity) / 1000
    st.info(f"Total Kapasitas: {panel_capacity:.2f} kWp")
    st.divider()

    # 03. INVERTER
    st.subheader("03. Inverter")

    total_inverter_types = len(inverter_data)
    if "inverter_slide_idx" not in st.session_state:
        st.session_state["inverter_slide_idx"] = 0

    if total_inverter_types > 1:
        col_prev, col_indicator, col_next = st.columns([1, 4, 1])

        with col_prev:
            if st.button("⬅️ Sebelumnya", key="prev_inverter", use_container_width=True):
                st.session_state["inverter_slide_idx"] = (
                    st.session_state["inverter_slide_idx"] - 1
                ) % total_inverter_types

        with col_indicator:
            current_idx = st.session_state["inverter_slide_idx"]
            st.markdown(
                f"<div style='text-align: center; padding-top: 6px; font-weight: 600;'>"
                f"Pilihan Inverter {current_idx + 1} dari {total_inverter_types}</div>",
                unsafe_allow_html=True
            )

        with col_next:
            if st.button("Berikutnya ➡️", key="next_inverter", use_container_width=True):
                st.session_state["inverter_slide_idx"] = (
                    st.session_state["inverter_slide_idx"] + 1
                ) % total_inverter_types

    inverter = inverter_data.iloc[st.session_state["inverter_slide_idx"]].to_dict()
    inverter_image = get_valid_image(inverter)

    inverter_quantity = show_product_card(
        name=inverter["name"],
        brand=inverter["brand"],
        description=inverter["description"],
        price=inverter["price"],
        image=inverter_image,
        quantity_label="Jumlah Inverter",
        default_quantity=int(st.session_state.get("inverter_quantity", 1)),
        key=f"input_inverter_quantity_{st.session_state['inverter_slide_idx']}",
        power_label=f"Kapasitas: {inverter['capacity']} W ({inverter['capacity'] / 1000:.1f} kW)"
    ) or 0

    total_inverter_capacity = (inverter["capacity"] * inverter_quantity) / 1000
    st.info(f"Total Kapasitas Inverter: {total_inverter_capacity:.2f} kW")

    st.divider()

    # 04. BATTERY STORAGE
    st.subheader("04. Penyimpanan Baterai")

    total_battery_types = len(battery_data)
    if "battery_slide_idx" not in st.session_state:
        st.session_state["battery_slide_idx"] = 0

    if total_battery_types > 1:
        col_prev, col_indicator, col_next = st.columns([1, 4, 1])

        with col_prev:
            if st.button("⬅️ Sebelumnya", key="prev_battery", use_container_width=True):
                st.session_state["battery_slide_idx"] = (
                    st.session_state["battery_slide_idx"] - 1
                ) % total_battery_types

        with col_indicator:
            current_idx = st.session_state["battery_slide_idx"]
            st.markdown(
                f"<div style='text-align: center; padding-top: 6px; font-weight: 600;'>"
                f"Pilihan Baterai {current_idx + 1} dari {total_battery_types}</div>",
                unsafe_allow_html=True
            )

        with col_next:
            if st.button("Berikutnya ➡️", key="next_battery", use_container_width=True):
                st.session_state["battery_slide_idx"] = (
                    st.session_state["battery_slide_idx"] + 1
                ) % total_battery_types

    battery = battery_data.iloc[st.session_state["battery_slide_idx"]].to_dict()
    battery_image = get_valid_image(battery)

    battery_quantity = show_product_card(
        name=battery["name"],
        brand=battery["brand"],
        description=battery["description"],
        price=battery["price"],
        image=battery_image,
        quantity_label="Jumlah Baterai",
        default_quantity=int(st.session_state.get("battery_quantity", 1)),
        key=f"input_battery_quantity_{st.session_state['battery_slide_idx']}",
        power_label=f"Kapasitas: {battery['capacity']} Wh ({battery['capacity'] / 1000:.1f} kWh)"
    ) or 0

    total_battery_capacity = (battery["capacity"] * battery_quantity) / 1000
    st.info(f"Total Kapasitas Baterai: {total_battery_capacity:.2f} kWh")
    st.divider()

    # 05. SUPPORTING COMPONENTS
    st.subheader("05. Komponen Pendukung")
    st.caption(
        "Gunakan Sebelumnya/Berikutnya untuk melihat tiap jenis komponen. Atur jumlah ke 0 "
        "jika tidak ingin menambahkannya. Pilihan ini tidak memengaruhi "
        "perhitungan kapasitas maupun biaya sistem."
    )

    total_support_types = len(supporting_data)
    if total_support_types:
        if "support_slide_idx" not in st.session_state:
            st.session_state["support_slide_idx"] = 0
        st.session_state["support_slide_idx"] %= total_support_types

        if total_support_types > 1:
            col_prev, col_indicator, col_next = st.columns([1, 4, 1])

            with col_prev:
                if st.button("⬅️ Sebelumnya", key="prev_support", use_container_width=True):
                    st.session_state["support_slide_idx"] = (
                        st.session_state["support_slide_idx"] - 1
                    ) % total_support_types

            with col_next:
                if st.button("Berikutnya ➡️", key="next_support", use_container_width=True):
                    st.session_state["support_slide_idx"] = (
                        st.session_state["support_slide_idx"] + 1
                    ) % total_support_types

            with col_indicator:
                current_idx = st.session_state["support_slide_idx"]
                st.markdown(
                    f"<div style='text-align: center; padding-top: 6px; font-weight: 600;'>"
                    f"Pilihan komponen {current_idx + 1} dari {total_support_types}</div>",
                    unsafe_allow_html=True
                )

        current_idx = st.session_state["support_slide_idx"]
        supporting_component = supporting_data.iloc[current_idx].to_dict()
        support_quantities = st.session_state.get("support_quantities", {})
        support_quantity = show_product_card(
            name=supporting_component["name"],
            brand=supporting_component["brand"],
            description=supporting_component["description"],
            price=supporting_component.get("price"),
            image=get_valid_image(supporting_component),
            quantity_label=(
                f"Jumlah ({supporting_component['quantity_unit']}; 0 = tidak dipilih)"
            ),
            default_quantity=int(support_quantities.get(supporting_component["name"], 0)),
            key=f"input_support_quantity_{current_idx}"
        ) or 0

        support_quantities[supporting_component["name"]] = support_quantity
        st.session_state["support_quantities"] = support_quantities
        selected_supporting_components = [
            {
                "name": component["name"],
                "quantity": support_quantities.get(component["name"], 0),
                "quantity_unit": component["quantity_unit"]
            }
            for component in supporting_data.to_dict("records")
            if support_quantities.get(component["name"], 0) > 0
        ]
    else:
        selected_supporting_components = []
        st.info("Belum ada pilihan komponen pendukung.")

    st.info(
        "Untuk instalasi nyata, kabel dan perangkat proteksi harus dipilih "
        "sesuai tegangan, arus, dan rancangan sistem."
    )

    st.divider()

    # 06. RINGKASAN KONFIGURASI
    total_cost = (
        solar_panel["price"] * panel_quantity
        + inverter["price"] * inverter_quantity
        + battery["price"] * battery_quantity
    )

    show_configuration_summary(
        panel_capacity=panel_capacity,
        inverter_capacity=total_inverter_capacity,
        daily_consumption=daily_consumption,
        total_cost=total_cost,
        panel_quantity=panel_quantity,
        inverter_quantity=inverter_quantity,
        supporting_components=selected_supporting_components,
        battery_capacity=total_battery_capacity,
        battery_quantity=battery_quantity
    )

    # MENYIMPAN KONFIGURASI
    st.session_state["daily_consumption"] = daily_consumption
    st.session_state["panel_quantity"] = panel_quantity
    st.session_state["inverter_quantity"] = inverter_quantity
    st.session_state["battery_quantity"] = battery_quantity
    st.session_state["supporting_components"] = selected_supporting_components

    st.session_state["panel_capacity"] = panel_capacity
    st.session_state["total_inverter_capacity"] = total_inverter_capacity
    st.session_state["battery_capacity"] = total_battery_capacity
    st.session_state["total_cost"] = total_cost

    st.session_state["solar_panel"] = solar_panel
    st.session_state["inverter"] = inverter
    st.session_state["battery"] = battery

    # 07. VALIDASI UNTUK PER KOMPONEN 
    st.divider()
    st.subheader("07. Validasi Konfigurasi Sistem")

    is_valid = True
    has_warning = False

    battery_capacity_kwh = total_battery_capacity
    scc_max_ampere = 0
    system_voltage = 0

    # Validasi Dasar jika belum milih komponen
    if panel_quantity == 0 or inverter_quantity == 0:
        st.warning("Silakan pilih jumlah panel surya dan inverter yang dibutuhkan.")
        is_valid = False
    elif total_inverter_capacity <= 0 or panel_capacity <= 0:
        st.error("Kapasitas panel atau inverter tidak valid. Periksa kembali spesifikasi komponen.")
        is_valid = False
    else:

        # PERBANDINGAN PANEL SURYA vs INVERTER (DC/AC Rasio)
        dc_ac_ratio = panel_capacity / total_inverter_capacity

        if dc_ac_ratio > 1.35:
            st.warning(
                f" **Rasio DC/AC Terlalu Tinggi ({dc_ac_ratio:.0%}):** Kapasitas PV ({panel_capacity:.2f} kWp) "
                f"melebihi batas aman 135% dari kapasitas inverter ({total_inverter_capacity:.2f} kW). "
                "Berpotensi menyebabkan pemotongan daya (clipping) berlebih."
            )
            has_warning = True
        elif dc_ac_ratio > 1.0:
            st.info(
                f" **Rasio DC/AC Optimal ({dc_ac_ratio:.0%}):** Kapasitas PV ({panel_capacity:.2f} kWp) sedikit "
                f"lebih besar dari inverter ({total_inverter_capacity:.2f} kW). Kondisi oversizing ini wajar "
                "untuk memaksimalkan produksi energi."
            )
        elif dc_ac_ratio < 0.7:
            st.warning(
                f" **Rasio DC/AC Terlalu Rendah ({dc_ac_ratio:.0%}):** Kapasitas PV ({panel_capacity:.2f} kWp) "
                f"jauh lebih kecil dari inverter ({total_inverter_capacity:.2f} kW). "
                "Sistem berisiko gagal mencapai tegangan start-up inverter."
            )
            has_warning = True

        # PERBANDINGAN PANEL SURYA vs SCC (Batas Arus Pengisian)
    
        # Pengecekan ini aktif jika menggunakan SCC eksternal (scc_max_ampere > 0)
        if scc_max_ampere > 0 and system_voltage > 0:
            # Estimasi arus maksimal dari panel (Watt / Volt)
            estimated_pv_current = (panel_capacity * 1000) / system_voltage
            if estimated_pv_current > scc_max_ampere:
                st.error(
                    f" **Kapasitas SCC Tidak Mencukupi:** Estimasi arus dari panel ({estimated_pv_current:.1f} A) "
                    f"melebihi kapasitas maksimal SCC ({scc_max_ampere:.1f} A) pada sistem {system_voltage}V. "
                    "Berisiko kerusakan permanen pada SCC!"
                )
                is_valid = False
            elif estimated_pv_current > (scc_max_ampere * 0.85):
                st.warning(
                    f" **Beban SCC Mendekati Batas Maksimal:** Estimasi arus PV ({estimated_pv_current:.1f} A) "
                    f"mencapai >85% dari kapasitas SCC ({scc_max_ampere:.1f} A). "
                    "Disarankan menambah kapasitas SCC untuk faktor keamanan."
                )
                has_warning = True

        # PERBANDINGAN VALIDASI BATERAI (Off-Grid)
        if battery_capacity_kwh > 0:
            # Panel Surya vs Baterai (Kapasitas Simpan & Arus Cas)
            batt_to_pv_ratio = battery_capacity_kwh / panel_capacity

            if batt_to_pv_ratio < 0.5:
                st.warning(
                    f" **Kapasitas Baterai Terlalu Kecil vs Panel:** Kapasitas baterai ({battery_capacity_kwh:.2f} kWh) "
                    f"kurang dari setengah kapasitas PV ({panel_capacity:.2f} kWp). "
                    "Arus pengisian berisiko merusak sel baterai dan energi surya tidak akan tertampung maksimal."
                )
                has_warning = True
            elif batt_to_pv_ratio < 1.0:
                st.info(
                    f" **Info Kapasitas Baterai:** Kapasitas baterai ({battery_capacity_kwh:.2f} kWh) lebih kecil "
                    f"dari kapasitas PV ({panel_capacity:.2f} kWp). Pastikan batas arus cas (max charging current) "
                    "diatur sesuai datasheet baterai."
                )

            # perbandingan Inverter vs Baterai 
            # Baterai (kWh) sebaiknya minimal setara dengan kapasitas daya inverter (kW)
            if battery_capacity_kwh < total_inverter_capacity:
                st.warning(
                    f" **Kapasitas Baterai Lebih Kecil dari Daya Inverter:** Baterai ({battery_capacity_kwh:.2f} kWh) "
                    f"berisiko mengalami lonjakan arus tarik (over-discharge) jika inverter ({total_inverter_capacity:.2f} kW) "
                    "bekerja pada beban penuh."
                )
                has_warning = True

    # KESIMPULAN VALIDASI
    if is_valid and not has_warning:
        st.success("✅ **Semua Pemeriksaan Konfigurasi Lolos!** Spesifikasi antar komponen sudah seimbang dan aman.")
    elif is_valid and has_warning:
        st.info("💡 **Konfigurasi Dapat Digunakan dengan Catatan:** Harap perhatikan peringatan di atas sebelum instalasi.")

    # 08. NAVIGATION BUTTONS
    st.divider()
    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        if st.button("⬅️ Kembali ke Beranda", use_container_width=True):
            st.switch_page("app.py")

    with col_btn2:
        if st.button(
            "Lanjutkan ke Dasbor Simulasi 📊",
            type="primary",
            disabled=not is_valid,
            use_container_width=True
        ):
            st.switch_page("pages/2_Dashboard.py")


# RUN PAGE
if __name__ == "__main__":
    main()