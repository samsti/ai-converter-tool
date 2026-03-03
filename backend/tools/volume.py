from langchain_core.tools import tool


@tool
def gallons_to_liters(gallons: float) -> str:
    """Convert gallons to liters.
    Use this when the user wants to convert volume from gallons (US gallons) to liters (L).
    Input: a numeric volume value in gallons.
    """
    liters = gallons * 3.78541
    return f"{gallons} gallons = {liters:.4f} liters"


@tool
def liters_to_gallons(liters: float) -> str:
    """Convert liters to gallons.
    Use this when the user wants to convert volume from liters (L) to gallons (US gallons).
    Input: a numeric volume value in liters.
    """
    gallons = liters / 3.78541
    return f"{liters} liters = {gallons:.4f} gallons"
