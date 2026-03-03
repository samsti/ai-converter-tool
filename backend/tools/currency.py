from langchain_core.tools import tool

USD_TO_EUR_RATE = 0.92


@tool
def usd_to_eur(usd: float) -> str:
    """Convert US dollars to Euros.
    Use this when the user wants to convert currency from USD (US dollars) to EUR (Euros).
    Uses a fixed exchange rate of 0.92 EUR per USD.
    Input: a numeric monetary value in US dollars.
    """
    eur = usd * USD_TO_EUR_RATE
    return f"${usd:.2f} USD = €{eur:.2f} EUR (fixed rate: 1 USD = {USD_TO_EUR_RATE} EUR)"


@tool
def eur_to_usd(eur: float) -> str:
    """Convert Euros to US dollars.
    Use this when the user wants to convert currency from EUR (Euros) to USD (US dollars).
    Uses a fixed exchange rate of 0.92 EUR per USD.
    Input: a numeric monetary value in Euros.
    """
    usd = eur / USD_TO_EUR_RATE
    return f"€{eur:.2f} EUR = ${usd:.2f} USD (fixed rate: 1 EUR = {1 / USD_TO_EUR_RATE:.4f} USD)"
