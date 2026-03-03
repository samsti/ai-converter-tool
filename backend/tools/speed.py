from langchain_core.tools import tool


@tool
def mph_to_kmh(mph: float) -> str:
    """Convert miles per hour to kilometers per hour.
    Use this when the user wants to convert speed from mph (miles per hour) to km/h (kilometers per hour).
    Input: a numeric speed value in miles per hour.
    """
    kmh = mph * 1.60934
    return f"{mph} mph = {kmh:.4f} km/h"


@tool
def kmh_to_mph(kmh: float) -> str:
    """Convert kilometers per hour to miles per hour.
    Use this when the user wants to convert speed from km/h (kilometers per hour) to mph (miles per hour).
    Input: a numeric speed value in kilometers per hour.
    """
    mph = kmh / 1.60934
    return f"{kmh} km/h = {mph:.4f} mph"
