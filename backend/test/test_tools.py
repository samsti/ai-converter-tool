import sys
import os

# Ensure imports resolve from the backend/ directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from tools.weight import kg_to_lbs, lbs_to_kg
from tools.temperature import celsius_to_fahrenheit, fahrenheit_to_celsius
from tools.distance import meters_to_feet, feet_to_meters
from tools.speed import mph_to_kmh, kmh_to_mph
from tools.volume import gallons_to_liters, liters_to_gallons
from tools.currency import usd_to_eur, eur_to_usd


class TestWeightTools:
    def test_kg_to_lbs_standard(self):
        result = kg_to_lbs.invoke({"kg": 100})
        assert "220" in result
        assert "lbs" in result

    def test_kg_to_lbs_zero(self):
        result = kg_to_lbs.invoke({"kg": 0})
        assert "0" in result

    def test_lbs_to_kg_standard(self):
        result = lbs_to_kg.invoke({"lbs": 220.462})
        assert "kg" in result
        # 220.462 lbs ≈ 100 kg
        assert "100" in result

    def test_kg_to_lbs_small(self):
        result = kg_to_lbs.invoke({"kg": 1})
        assert "2.2046" in result


class TestTemperatureTools:
    def test_celsius_to_fahrenheit_boiling(self):
        result = celsius_to_fahrenheit.invoke({"celsius": 100})
        assert "212" in result
        assert "°F" in result

    def test_celsius_to_fahrenheit_freezing(self):
        result = celsius_to_fahrenheit.invoke({"celsius": 0})
        assert "32" in result

    def test_fahrenheit_to_celsius_freezing(self):
        result = fahrenheit_to_celsius.invoke({"fahrenheit": 32})
        assert "0" in result
        assert "°C" in result

    def test_fahrenheit_to_celsius_body_temp(self):
        result = fahrenheit_to_celsius.invoke({"fahrenheit": 98.6})
        assert "37" in result


class TestDistanceTools:
    def test_meters_to_feet_one_meter(self):
        result = meters_to_feet.invoke({"meters": 1})
        assert "3.28" in result
        assert "ft" in result

    def test_meters_to_feet_hundred(self):
        result = meters_to_feet.invoke({"meters": 100})
        assert "328" in result

    def test_feet_to_meters_standard(self):
        result = feet_to_meters.invoke({"feet": 3.28084})
        assert "1" in result
        assert "m" in result

    def test_meters_to_feet_zero(self):
        result = meters_to_feet.invoke({"meters": 0})
        assert "0" in result


class TestSpeedTools:
    def test_mph_to_kmh_sixty(self):
        result = mph_to_kmh.invoke({"mph": 60})
        assert "96" in result
        assert "km/h" in result

    def test_kmh_to_mph_hundred(self):
        result = kmh_to_mph.invoke({"kmh": 100})
        assert "62" in result
        assert "mph" in result


class TestVolumeTools:
    def test_gallons_to_liters_one(self):
        result = gallons_to_liters.invoke({"gallons": 1})
        assert "3.78" in result
        assert "liters" in result

    def test_liters_to_gallons_standard(self):
        result = liters_to_gallons.invoke({"liters": 3.78541})
        assert "1" in result
        assert "gallons" in result


class TestCurrencyTools:
    def test_usd_to_eur(self):
        result = usd_to_eur.invoke({"usd": 100})
        assert "92" in result
        assert "EUR" in result

    def test_eur_to_usd(self):
        result = eur_to_usd.invoke({"eur": 92})
        assert "100" in result
        assert "USD" in result
