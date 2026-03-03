from langchain_core.tools import tool


@tool
def celsius_to_fahrenheit(celsius: float) -> str:
    """Convert Celsius to Fahrenheit.
    Use this when the user wants to convert temperature from Celsius (°C) to Fahrenheit (°F).
    Input: a numeric temperature value in degrees Celsius.
    """
    fahrenheit = (celsius * 9 / 5) + 32
    return f"{celsius}°C = {fahrenheit:.2f}°F"


@tool
def fahrenheit_to_celsius(fahrenheit: float) -> str:
    """Convert Fahrenheit to Celsius.
    Use this when the user wants to convert temperature from Fahrenheit (°F) to Celsius (°C).
    Input: a numeric temperature value in degrees Fahrenheit.
    """
    celsius = (fahrenheit - 32) * 5 / 9
    return f"{fahrenheit}°F = {celsius:.2f}°C"
