from langchain_core.tools import tool


@tool
def meters_to_feet(meters: float) -> str:
    """Convert meters to feet.
    Use this when the user wants to convert distance from meters (m) to feet (ft).
    Input: a numeric distance value in meters.
    """
    feet = meters * 3.28084
    return f"{meters} m = {feet:.4f} ft"


@tool
def feet_to_meters(feet: float) -> str:
    """Convert feet to meters.
    Use this when the user wants to convert distance from feet (ft) to meters (m).
    Input: a numeric distance value in feet.
    """
    meters = feet / 3.28084
    return f"{feet} ft = {meters:.4f} m"
