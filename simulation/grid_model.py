try:
    import pandapower as pp
except ImportError:
    pp = None

def create_grid_model(
    pv_capacity,
    daily_consumption,
    inverter_capacity,
    battery_capacity=0,
    voltage=0.4,
    grid_voltage=20,
    power_factor=0.95
):
    """
    Create a simple residential On-Grid solar PV network.
    Parameters:
        pv_capacity (float): PV capacity in kWp.
        daily_consumption (float): Household energy consumption in kWh/day.
        inverter_capacity (float): Inverter capacity in kW.
        battery_capacity (float): Battery capacity in kWh.
        voltage (float): Low voltage bus nominal voltage in kV.
        grid_voltage (float): Grid voltage in kV.
        power_factor (float): Household load power factor.

    Returns:
        pandapowerNet: Electrical network model.
    """

    if pp is None:
        raise ImportError(
            "Library 'pandapower' belum terpasang. "
            "Silakan install dengan: pip install pandapower"
        )

    # 1. Create empty network
    net = pp.create_empty_network(
        name="SolarSim On-Grid System"
    )

    # 2. Create grid bus (20 kV)
    bus_grid = pp.create_bus(
        net,
        vn_kv=grid_voltage,
        name="PLN Grid Bus",
        geodata=(0.0, 1.0)
    )

    # 3. Create household bus (0.4 kV)
    bus_house = pp.create_bus(
        net,
        vn_kv=voltage,
        name="Residential AC Bus",
        geodata=(2.0, 1.0)
    )

    # 4. Create transformer
    pp.create_transformer_from_parameters(
        net,
        hv_bus=bus_grid,
        lv_bus=bus_house,
        sn_mva=0.1,
        vn_hv_kv=grid_voltage,
        vn_lv_kv=voltage,
        vk_percent=4.0,
        vkr_percent=1.0,
        pfe_kw=0.3,
        i0_percent=0.1,
        name="Distribution Transformer"
    )

    # 5. Connect PLN to grid bus
    pp.create_ext_grid(
        net,
        bus=bus_grid,
        vm_pu=1.0,
        name="PLN"
    )

    # 6. Convert daily energy consumption to average power
    load_kw = daily_consumption / 24

    # Calculate reactive power based on power factor
    load_kvar = load_kw * (
        (1 - power_factor**2)**0.5 / power_factor
    )

    # 7. Create household load
    pp.create_load(
        net,
        bus=bus_house,
        p_mw=load_kw / 1000,
        q_mvar=load_kvar / 1000,
        name="Household Load"
    )

    # 8. Calculate active power from PV
    pv_power_kw = min(
        pv_capacity,
        inverter_capacity
    )

    # 9. Create solar PV generator
    pp.create_sgen(
        net,
        bus=bus_house,
        p_mw=pv_power_kw / 1000,
        q_mvar=0,
        name="Solar PV"
    )

    # 10. Create battery storage if configured
    if battery_capacity > 0:
        pp.create_storage(
            net,
            bus=bus_house,
            p_mw=0,
            max_e_mwh=battery_capacity / 1000,
            name="Battery Storage"
        )

    return net


def run_grid_simulation(net):
    """
    Run steady-state power flow simulation.
    """

    if pp is None:
        raise ImportError(
            "Library 'pandapower' belum terpasang. "
            "Silakan install dengan: pip install pandapower"
        )

    pp.runpp(net)

    return {
        "bus_voltage_pu": net.res_bus.vm_pu.iloc[-1],
        "active_power_mw": net.res_ext_grid.p_mw.iloc[0],
        "reactive_power_mvar": net.res_ext_grid.q_mvar.iloc[0],
        "grid_status": "Konvergen" if net.converged else "Tidak Konvergen"
    }
