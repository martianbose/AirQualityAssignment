import pytest

from app.main import calculate_aqi_category


def test_aqi_categories() -> None:
    assert calculate_aqi_category(5.0) == "Good"
    assert calculate_aqi_category(20.0) == "Moderate"
    assert calculate_aqi_category(45.0) == "Unhealthy for Sensitive Groups"
    assert calculate_aqi_category(100.0) == "Unhealthy"
    assert calculate_aqi_category(200.0) == "Very Unhealthy"


def test_negative_pm25_raises() -> None:
    with pytest.raises(ValueError):
        calculate_aqi_category(-1.0)
