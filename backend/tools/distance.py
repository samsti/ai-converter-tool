from langchain_core.tools import tool

MILES_TO_METERS = 1609.344


@tool
def miles_to_meters(miles: float) -> str:
    """Convert miles to meters.
    Use this when the user wants to convert distance from miles (mi) to meters (m).
    Input: a numeric distance value in miles.
    """
    meters = miles * MILES_TO_METERS
    return f"{miles} mi = {meters:.4f} m"


@tool
def meters_to_miles(meters: float) -> str:
    """Convert meters to miles.
    Use this when the user wants to convert distance from meters (m) to miles (mi).
    Input: a numeric distance value in meters.
    """
    miles = meters / MILES_TO_METERS
    return f"{meters} m = {miles:.4f} mi"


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
