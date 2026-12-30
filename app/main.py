from fastapi import FastAPI, HTTPException, Query

app = FastAPI(title="Air Quality Assignment")


def calculate_aqi_category(pm25: float) -> str:
    """Map PM2.5 concentration (ug/m^3) to a qualitative AQI band."""
    if pm25 < 0:
        raise ValueError("PM2.5 must be non-negative.")
    if pm25 <= 12.0:
        return "Good"
    if pm25 <= 35.4:
        return "Moderate"
    if pm25 <= 55.4:
        return "Unhealthy for Sensitive Groups"
    if pm25 <= 150.4:
        return "Unhealthy"
    return "Very Unhealthy"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/aqi")
def get_aqi(pm25: float = Query(..., description="PM2.5 concentration in ug/m^3")) -> dict[str, object]:
    try:
        category = calculate_aqi_category(pm25)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"pm25": pm25, "category": category}
