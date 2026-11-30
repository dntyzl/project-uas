import streamlit as st

from components.navbar import show_navbar
from simulation.calculations.pv_calculation import (
    calculate_pv_production
)
from simulation.calculations.cost_calculation import (
    calculate_financials
)
from simulation.grid_model import (
    create_grid_model,
    run_grid_simulation
)
from simulation.visualization import (
    show_network_topology,
    show_simulation_results
)

st.set_page_config(
    page_title="SolarSim | Dasbor",
    page_icon="☀️",
    layout="wide"
)

def load_css():
    try:
        with open("assets/style.css", "r") as file:
            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        pass

def main():

    load_css()
    show_navbar()

    st.title("Dasbor SolarSim")
    st.caption(
        "Desain & Simulasi Solar PV On-Grid Residensial"
    )

    st.divider()

    # GET CONFIGURATION
    pv_capacity = st.session_state.get(
        "panel_capacity", 0
    )
    inverter_capacity = st.session_state.get(
        "total_inverter_capacity", 0
    )
    daily_consumption = st.session_state.get(
        "daily_consumption", 0
    )
    total_cost = st.session_state.get(
        "total_cost", 0
    )

    panel_quantity = st.session_state.get(
        "panel_quantity", 0
    )

    inverter_quantity = st.session_state.get(
        "inverter_quantity", 0
    )

    battery_capacity = st.session_state.get(
        "battery_capacity", 0
    )

    battery_quantity = st.session_state.get(
        "battery_quantity", 0
    )

    if (
        pv_capacity <= 0
        or inverter_capacity <= 0
        or daily_consumption <= 0
    ):
        st.warning(
            "Silakan lengkapi konfigurasi sistem Anda terlebih dahulu."
        )

        if st.button("Ke Halaman Konfigurasi"):
            st.switch_page("pages/1_Konfigurasi.py")

        return

    # =====================================
    # 2. SYSTEM CONFIGURATION
    # =====================================

    st.header("01. Konfigurasi Sistem")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Kapasitas PV",
            f"{pv_capacity:.2f} kWp"
        )

    with col2:
        st.metric(
            "Kapasitas Inverter",
            f"{inverter_capacity:.2f} kW"
        )

    with col3:
        st.metric(
            "Kapasitas Baterai",
            f"{battery_capacity:.2f} kWh"
        )

    with col4:
        st.metric(
            "Konsumsi Harian",
            f"{daily_consumption:.2f} kWh"
        )

    st.caption(
        f"Panel surya: {panel_quantity} unit | "
        f"Inverter: {inverter_quantity} unit | "
        f"Baterai: {battery_quantity} unit"
    )

    st.divider()

    # =====================================
    # 3. SIMULATION PARAMETERS
    # =====================================

    st.header("02. Parameter Simulasi")

    with st.expander(
        "Sesuaikan Parameter Simulasi",
        expanded=True
    ):

        col1, col2, col3 = st.columns(3)

        with col1:
            psh = st.slider(
                "Jam Matahari Puncak (Peak Sun Hours)",
                min_value=3.0,
                max_value=6.0,
                value=4.5,
                step=0.1
            )

        with col2:
            performance_ratio = st.slider(
                "Rasio Performa (Performance Ratio)",
                min_value=0.60,
                max_value=0.90,
                value=0.78,
                step=0.01
            )

        with col3:
            tariff = st.number_input(
                "Tarif Listrik (Rp/kWh)",
                min_value=0.0,
                value=1444.70,
                step=10.0
            )

    st.divider()

    # =====================================
    # 4. PV PRODUCTION CALCULATION
    # =====================================

    st.header("03. Produksi Energi Surya")

    production = calculate_pv_production(
        pv_capacity,
        peak_sun_hours=psh,
        performance_ratio=performance_ratio
    )

    financial = calculate_financials(
        total_cost,
        production["annual_kwh"],
        tariff_per_kwh=tariff
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Produksi Harian",
            f"{production['daily_kwh']:.2f} kWh"
        )

    with col2:
        st.metric(
            "Produksi Bulanan",
            f"{production['monthly_kwh']:.2f} kWh"
        )

    with col3:
        st.metric(
            "Produksi Tahunan",
            f"{production['annual_kwh']:,.2f} kWh"
        )

    st.caption(
        "Produksi energi merupakan estimasi berdasarkan kapasitas PV, "
        "Jam Matahari Puncak (Peak Sun Hours), dan Rasio Performa (Performance Ratio)."
    )

    st.divider()

    # =====================================
    # 5. FINANCIAL ANALYSIS
    # =====================================

    st.header("04. Analisis Finansial")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Penghematan Bulanan",
            f"Rp {financial['monthly_savings']:,.0f}"
        )

    with col2:
        st.metric(
            "Penghematan Tahunan",
            f"Rp {financial['annual_savings']:,.0f}"
        )

    with col3:
        payback = financial["payback_years"]

        st.metric(
            "Periode Balik Modal",
            f"{payback:.2f} tahun"
            if payback > 0 else "N/A"
        )

    st.metric(
        "Investasi Awal",
        f"Rp {total_cost:,.0f}"
    )

    st.caption(
        "Penghematan merupakan estimasi teoretis dengan asumsi seluruh "
        "energi PV menggantikan listrik yang dibeli dari PLN. "
        "Penghematan aktual bergantung pada konsumsi mandiri dan aturan ekspor listrik."
    )

    st.divider()

    # =====================================
    # 6. POWER FLOW SIMULATION
    # =====================================

    st.header("05. Simulasi Pandapower")

    if st.button(
        "Jalankan Simulasi Aliran Daya",
        type="primary",
        use_container_width=True
    ):

        try:
            net = create_grid_model(
                pv_capacity=pv_capacity,
                daily_consumption=daily_consumption,
                inverter_capacity=inverter_capacity,
                battery_capacity=battery_capacity
            )

            results = run_grid_simulation(net)

            st.session_state["simulation_net"] = net
            st.session_state["simulation_results"] = results

            st.success(
                "Simulasi aliran daya berhasil diselesaikan!"
            )

        except Exception as error:
            st.error(
                f"Simulasi gagal: {error}"
            )

    # =====================================
    # 7. DISPLAY SIMULATION
    # =====================================

    net = st.session_state.get("simulation_net")

    if net is not None:

        st.divider()

        st.header("06. Topologi Jaringan")

        pv_watts = pv_capacity * 1000 * performance_ratio
        scc_watts = pv_watts * 0.95
        active_load = (daily_consumption / 24) * 1000
        batt_soc = 70 if battery_capacity > 0 else 0
        inverter_eff = 0.93
        weather_mode = "☀️ Terik"

        show_network_topology(
            net,
            pv_watts=pv_watts,
            scc_watts=scc_watts,
            active_load=active_load,
            batt_soc=batt_soc,
            inverter_eff=inverter_eff,
            weather_mode=weather_mode
        )

        st.divider()

        st.header("07. Hasil Simulasi")

        show_simulation_results(net)

    # =====================================
    # 8. NAVIGATION
    # =====================================

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button(
            "Kembali ke Konfigurasi",
            use_container_width=True
        ):
            st.switch_page("pages/1_Konfigurasi.py")

    with col2:
        if st.button(
            "Kembali ke Beranda",
            use_container_width=True
        ):
            st.switch_page("app.py")

if __name__ == "__main__":
    main()