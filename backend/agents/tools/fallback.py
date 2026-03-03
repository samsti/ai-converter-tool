from langchain_core.tools import tool


@tool
def handle_unsupported_conversion(query: str) -> str:
    """Handle unsupported conversion requests gracefully.
    Use this tool as a last resort when the user's conversion request does not match
    any of the available conversion tools (weight, temperature, distance, speed, volume, currency).
    Input: the original user query that could not be handled.
    """
    supported = [
        "Weight: kg ↔ lbs",
        "Temperature: Celsius ↔ Fahrenheit",
        "Distance: meters ↔ feet",
        "Speed: mph ↔ km/h",
        "Volume: gallons ↔ liters",
        "Currency: USD ↔ EUR",
    ]
    supported_list = "\n".join(f"  • {s}" for s in supported)
    return (
        f"Sorry, I couldn't handle the conversion: \"{query}\"\n\n"
        f"I currently support the following conversions:\n{supported_list}\n\n"
        f"Please try rephrasing your request using one of these supported types."
    )
