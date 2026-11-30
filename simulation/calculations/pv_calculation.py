
def calculate_pv_production(
    pv_capacity,
    peak_sun_hours=4.5,
    performance_ratio=0.78
):
    """
    Calculate estimated solar PV energy production.

    Parameters:
        pv_capacity (float): Total installed PV capacity in kWp.
        peak_sun_hours (float): Average daily peak sun hours.
        performance_ratio (float): Overall system performance ratio.

    Returns:
        dict: Estimated daily, monthly, and annual energy production.
    """

    # Daily energy production
    daily_kwh = (
        pv_capacity
        * peak_sun_hours
        * performance_ratio
    )

    # Monthly energy production (30 days)
    monthly_kwh = daily_kwh * 30

    # Annual energy production (365 days)
    annual_kwh = daily_kwh * 365

    return {
        "daily_kwh": daily_kwh,
        "monthly_kwh": monthly_kwh,
        "annual_kwh": annual_kwh
    }
