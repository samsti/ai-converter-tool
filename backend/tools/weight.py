from langchain_core.tools import tool


@tool
def kg_to_lbs(kg: float) -> str:
    """Convert kilograms to pounds.
    Use this when the user wants to convert weight from kilograms (kg) to pounds (lbs).
    Input: a numeric value in kilograms.
    """
    lbs = kg * 2.20462
    return f"{kg} kg = {lbs:.4f} lbs"


@tool
def lbs_to_kg(lbs: float) -> str:
    """Convert pounds to kilograms.
    Use this when the user wants to convert weight from pounds (lbs) to kilograms (kg).
    Input: a numeric value in pounds.
    """
    kg = lbs / 2.20462
    return f"{lbs} lbs = {kg:.4f} kg"
