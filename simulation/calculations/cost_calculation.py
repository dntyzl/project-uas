
def calculate_financials(
    total_cost,
    annual_kwh,
    tariff_per_kwh=1444.70
):
    """
    Calculate estimated financial benefits of a solar PV system.

    Parameters:
        total_cost (float): Total initial investment in Rupiah.
        annual_kwh (float): Estimated annual PV energy production.
        tariff_per_kwh (float): Electricity tariff in Rupiah/kWh.

    Returns:
        dict: Financial calculation results.
    """

    # Estimated electricity savings
    annual_savings = annual_kwh * tariff_per_kwh

    monthly_savings = annual_savings / 12

    daily_savings = annual_savings / 365

    # Investment payback period
    if annual_savings > 0:
        payback_years = total_cost / annual_savings
    else:
        payback_years = 0

    return {
        "daily_savings": daily_savings,
        "monthly_savings": monthly_savings,
        "annual_savings": annual_savings,
        "payback_years": payback_years
    }
