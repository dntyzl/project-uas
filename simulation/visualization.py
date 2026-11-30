import streamlit as st
import streamlit.components.v1 as components


def show_network_topology(
    net,
    pv_watts=0.0,
    scc_watts=0.0,
    active_load=0.0,
    batt_soc=70,
    inverter_eff=0.93,
    weather_mode="☀️ Terik"
):
    """
    Menampilkan visualisasi topologi & aliran energi PLTS secara interaktif (SVG/HTML)
    menggantikan simple_plot pandapower agar lebih stabil dan informatif.
    """
    st.subheader("Topologi Jaringan Listrik & Aliran Energi")

    is_powered = active_load > 0
    dc_needed_now = (active_load / inverter_eff) if is_powered else 0.0

    # Warna latar langit berdasarkan mode cuaca
    if "Terik" in weather_mode:
        bg_sky = "#0284c7"
    elif "Hujan" in weather_mode:
        bg_sky = "#334155"
    else:
        bg_sky = "#020617"

    # Logika animasi aliran daya PV -> SCC
    pv_active = (
        "stroke:#facc15; stroke-dasharray:10 8; animation:flow 1s linear infinite;"
        if pv_watts > 5
        else "stroke:#334155;"
    )

    # Logika animasi aliran daya Baterai (Charging vs Discharging vs Idle)
    if batt_soc <= 0:
        batt_active = "stroke:#334155;"
        batt_status = "Tidak Terpasang"
    elif pv_watts > 5 and scc_watts > dc_needed_now:
        # Surplus daya: Baterai mengisi (Charging - Biru)
        batt_active = "stroke:#38bdf8; stroke-dasharray:10 8; animation:flow 1s linear infinite;"
        batt_status = f"{batt_soc}% (Mengisi Daya)"
    elif is_powered and scc_watts < dc_needed_now:
        # Defisit daya: Baterai menyuplai beban (Discharging - Oranye)
        batt_active = "stroke:#fb923c; stroke-dasharray:10 8; animation:flowRev 1s linear infinite;"
        batt_status = f"{batt_soc}% (Menyuplai Beban)"
    else:
        # Standby / Idle
        batt_active = "stroke:#334155;"
        batt_status = f"{batt_soc}% (Siaga)"

    # Logika animasi aliran daya AC ke Beban
    ac_active = (
        "stroke:#4ade80; stroke-dasharray:10 8; animation:flow 0.9s linear infinite;"
        if is_powered
        else "stroke:#334155;"
    )

    # Ambil tegangan nominal bus rumah tangga dari net (misal 400V atau 220V)
    nominal_v = int(net.bus["vn_kv"].iloc[-1] * 1000) if (net is not None and not net.bus.empty) else 220

    svg_html = f"""
    <style>
      @keyframes flow {{ to {{ stroke-dashoffset: -36; }} }}
      @keyframes flowRev {{ to {{ stroke-dashoffset: 36; }} }}
      body {{ margin:0; background:{bg_sky}; border-radius:12px; font-family:sans-serif; }}
    </style>
    <svg viewBox="0 0 900 240" width="100%" height="240">
      <!-- Jalur Kabel / Aliran Daya -->
      <path d="M 150 115 L 330 115" fill="none" stroke-width="6" style="{pv_active}" />
      <path d="M 420 155 L 420 205 L 620 205 L 620 155" fill="none" stroke-width="6" style="{batt_active}" />
      <path d="M 510 115 L 710 115" fill="none" stroke-width="6" style="{ac_active}" />

      <!-- Node 1: Panel Surya -->
      <g transform="translate(30,70)">
        <rect width="120" height="90" rx="10" fill="#162032" stroke="#facc15" stroke-width="2"/>
        <text x="60" y="34" fill="#fff" font-size="12" font-weight="bold" text-anchor="middle">PANEL SURYA</text>
        <text x="60" y="56" fill="#facc15" font-size="14" font-weight="bold" text-anchor="middle">{pv_watts:.0f} W</text>
        <text x="60" y="74" fill="#94a3b8" font-size="10" text-anchor="middle">{weather_mode}</text>
      </g>

      <!-- Node 2: SCC + Inverter -->
      <g transform="translate(330,65)">
        <rect width="180" height="100" rx="10" fill="#162032" stroke="#38bdf8" stroke-width="2"/>
        <text x="90" y="32" fill="#fff" font-size="12" font-weight="bold" text-anchor="middle">SCC + INVERTER</text>
        <text x="90" y="55" fill="#38bdf8" font-size="14" font-weight="bold" text-anchor="middle">{f"{nominal_v}V AC" if is_powered else "SIAGA"}</text>
        <text x="90" y="76" fill="#94a3b8" font-size="10" text-anchor="middle">Keluaran SCC: {scc_watts:.0f} W</text>
      </g>

      <!-- Node 3: Beban Rumah -->
      <g transform="translate(710,70)">
        <rect width="160" height="90" rx="10" fill="#162032" stroke="#4ade80" stroke-width="2"/>
        <text x="80" y="34" fill="#fff" font-size="12" font-weight="bold" text-anchor="middle">BEBAN RUMAH</text>
        <text x="80" y="56" fill="#4ade80" font-size="14" font-weight="bold" text-anchor="middle">{active_load:.0f} W</text>
        <text x="80" y="74" fill="#94a3b8" font-size="10" text-anchor="middle">{"Menyala" if is_powered else "Mati"}</text>
      </g>

      <!-- Node 4: Baterai -->
      <g transform="translate(520,170)">
        <rect width="200" height="58" rx="10" fill="#162032" stroke="#fb923c" stroke-width="2"/>
        <text x="100" y="24" fill="#fff" font-size="11" font-weight="bold" text-anchor="middle">BATERAI (ESS)</text>
        <text x="100" y="44" fill="#fb923c" font-size="12" font-weight="bold" text-anchor="middle">{batt_status}</text>
      </g>
    </svg>
    """
    components.html(svg_html, height=250)


def show_simulation_results(net):
    """
    Menampilkan hasil perhitungan Load Flow Pandapower (pp.runpp)
    dengan satuan yang mudah dipahami dan tabel teknis di dalam expander.
    """
    st.subheader("Hasil Aliran Daya (Power Flow)")

    if not getattr(net, "converged", False):
        st.error("Simulasi aliran daya tidak konvergen (did not converge).")
        return

    bus_voltage = net.res_bus.vm_pu
    grid_power = net.res_ext_grid.p_mw
    pv_power = net.res_sgen.p_mw if not net.res_sgen.empty else 0.0

    # Ambil tegangan nominal bus rumah tangga dari net (dalam Volt)
    nominal_kv = net.bus["vn_kv"].iloc[-1]
    voltage_volt = bus_voltage.iloc[-1] * nominal_kv * 1000

    grid_kw = grid_power.iloc[0] * 1000
    pv_kw = pv_power.sum() * 1000 if hasattr(pv_power, "sum") else 0.0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Tegangan Sistem",
            f"{voltage_volt:.1f} V",
            f"{bus_voltage.iloc[-1]:.3f} pu"
        )

    with col2:
        if grid_kw < 0:
            st.metric(
                "Surplus / Ekspor Daya",
                f"{abs(grid_kw):.2f} kW",
                "Kelebihan Produksi PV"
            )
        else:
            st.metric(
                "Suplai dari Grid / PLN",
                f"{grid_kw:.2f} kW",
                "Impor Daya"
            )

    with col3:
        st.metric(
            "Produksi Panel Surya",
            f"{pv_kw:.2f} kW"
        )

    st.divider()

    # Sembunyikan tabel mentah Pandapower di dalam expander agar UI bersih
    with st.expander("🔍 Lihat Detail Teknis Load Flow (Pandapower)", expanded=False):
        st.markdown("#### Ringkasan Bus (Tegangan & Daya)")
        bus_clean = net.res_bus[["vm_pu", "p_mw"]].copy()
        bus_clean.index = net.bus["name"]
        bus_clean["Tegangan (V)"] = bus_clean["vm_pu"] * net.bus["vn_kv"].values * 1000
        bus_clean["Daya Aktif (kW)"] = bus_clean["p_mw"] * 1000
        st.dataframe(bus_clean[["vm_pu", "Tegangan (V)", "Daya Aktif (kW)"]], use_container_width=True)

        if hasattr(net, "res_trafo") and not net.res_trafo.empty:
            st.markdown("#### Pembebanan Trafo Distribusi")
            trafo_clean = net.res_trafo[["loading_percent", "pl_mw"]].copy()
            trafo_clean.index = net.trafo["name"]
            trafo_clean["Rugi Daya (kW)"] = trafo_clean["pl_mw"] * 1000
            st.dataframe(trafo_clean[["loading_percent", "Rugi Daya (kW)"]], use_container_width=True)

        if hasattr(net, "res_line") and not net.res_line.empty:
            st.markdown("#### Pembebanan Kabel")
            st.dataframe(net.res_line[["loading_percent", "pl_mw"]], use_container_width=True)