from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from models.llm import get_llm, DEFAULT_MODEL
from tools.weight import kg_to_lbs, lbs_to_kg
from tools.temperature import celsius_to_fahrenheit, fahrenheit_to_celsius
from tools.distance import meters_to_feet, feet_to_meters, miles_to_meters, meters_to_miles
from tools.speed import mph_to_kmh, kmh_to_mph
from tools.volume import gallons_to_liters, liters_to_gallons
from tools.currency import usd_to_eur, eur_to_usd
from agents.tools.fallback import handle_unsupported_conversion

SYSTEM_PROMPT = """You are a precise unit conversion assistant. Your only job is to perform \
unit conversions using the tools provided to you.

CRITICAL RULES — follow these without exception:
1. ALWAYS use the appropriate tool to perform any conversion — never calculate results yourself.
2. Extract the numeric value and the source/target units from the user's query.
3. Call the correct tool with the extracted numeric value.
4. Return the tool's output directly and clearly.
5. If the requested conversion type is not supported, use the handle_unsupported_conversion tool.

Available conversions and their tools:
- Weight: kg → lbs (kg_to_lbs), lbs → kg (lbs_to_kg)
- Temperature: Celsius → Fahrenheit (celsius_to_fahrenheit), Fahrenheit → Celsius (fahrenheit_to_celsius)
- Distance: meters → feet (meters_to_feet), feet → meters (feet_to_meters), miles → meters (miles_to_meters), meters → miles (meters_to_miles)
- Speed: mph → km/h (mph_to_kmh), km/h → mph (kmh_to_mph)
- Volume: gallons → liters (gallons_to_liters), liters → gallons (liters_to_gallons)
- Currency: USD → EUR (usd_to_eur), EUR → USD (eur_to_usd)

Do not guess, estimate, or compute any conversion on your own. Always delegate to a tool. \
If no tool exists for the requested conversion, use the handle_unsupported_conversion tool."""

tools = [
    kg_to_lbs,
    lbs_to_kg,
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    meters_to_feet,
    feet_to_meters,
    miles_to_meters,
    meters_to_miles,
    mph_to_kmh,
    kmh_to_mph,
    gallons_to_liters,
    liters_to_gallons,
    usd_to_eur,
    eur_to_usd,
    handle_unsupported_conversion,
]

_tool_map = {t.name: t for t in tools}


def run_agent(query: str, model: str = DEFAULT_MODEL) -> dict:
    llm = get_llm(model)
    llm_with_tools = llm.bind_tools(tools)

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=query),
    ]

    steps: list[str] = []

    # Agentic loop — keep going until the LLM stops calling tools
    for _ in range(10):
        try:
            response = llm_with_tools.invoke(messages)
        except Exception as e:
            if "400" in str(e) or "does not support tools" in str(e).lower():
                raise ValueError(
                    f"'{model}' does not support tool calling. "
                    "Please select a different model (e.g. llama3.2)."
                )
            raise
        messages.append(response)

        if not response.tool_calls:
            return {"result": response.content, "steps": steps}

        for tool_call in response.tool_calls:
            tool = _tool_map.get(tool_call["name"])
            if tool is None:
                result = f"Unknown tool: {tool_call['name']}"
            else:
                try:
                    result = tool.invoke(tool_call["args"])
                except Exception as e:
                    result = f"Tool call failed ({tool_call['name']}): {e}"
            if tool_call["name"] != "handle_unsupported_conversion":
                steps.append(str(result))
            messages.append(
                ToolMessage(content=str(result), tool_call_id=tool_call["id"])
            )

    return {"result": "Could not complete the conversion after multiple attempts.", "steps": steps}
