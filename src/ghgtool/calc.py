"""Core formulas. No file reading here, only numbers in, numbers out."""

LB_TO_TONNE = 0.00045359237  # 1 pound = 0.00045359237 metric tonnes


def emissions_tonnes(mwh, rate_lb_per_mwh):
    """Emissions (tonnes CO2e) = electricity (MWh) x emission rate (lb CO2e per MWh) x lb-to-tonne."""
    if mwh < 0 or rate_lb_per_mwh < 0:
        raise ValueError("Electricity and emission rate must not be negative.")
    return mwh * rate_lb_per_mwh * LB_TO_TONNE


def ai_part(total, ai_share):
    """The part of the total that comes from AI. ai_share is between 0 and 1 (0.15 = 15%)."""
    if not 0 <= ai_share <= 1:
        raise ValueError("ai_share must be between 0 and 1.")
    return total * ai_share


def percent_change(base, new):
    """Change in percent: (new - base) / base x 100."""
    if base == 0:
        raise ValueError("Base value must not be zero.")
    return (new - base) / base * 100
