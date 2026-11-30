import streamlit as st
def show_configuration_summary(
    panel_capacity,
    inverter_capacity,
    daily_consumption,
    total_cost,
    panel_quantity,
    inverter_quantity,
    supporting_components,
    battery_capacity=0.0,
    battery_quantity=0
):
    st.subheader("06. Ringkasan Konfigurasi")

    # Kapasitas dan konsumsi
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Kapasitas Produksi",
            f"{panel_capacity:.2f} kWp"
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

    st.divider()

    # Jumlah komponen
    st.markdown("### Komponen Terpilih")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.write(f"Panel Surya: {panel_quantity} unit")

    with col2:
        st.write(f"Inverter: {inverter_quantity} unit")

    with col3:
        st.write(f"Baterai: {battery_quantity} unit")

    with col4:
        st.write(
            f"Komponen Pendukung Opsional: {len(supporting_components)} jenis"
        )

    if supporting_components:
        for component in supporting_components:
            st.write(
                f"- {component['name']}: {component['quantity']} "
                f"{component['quantity_unit']}"
            )
    else:
        st.caption("Tidak ada komponen pendukung opsional yang dipilih.")

    # Estimasi biaya
    st.markdown(
        "### Estimasi Biaya Total (tidak termasuk komponen pendukung opsional)"
    )
    st.success(f"Rp {total_cost:,.0f}")