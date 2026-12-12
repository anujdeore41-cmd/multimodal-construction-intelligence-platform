
import requests

from pydantic import BaseModel, Field
from typing import List


# ==========================================
# WEATHER REQUEST MODEL
# ==========================================

class WeatherRequest(BaseModel):
    location: str = Field(min_length=2, max_length=100)
    work_type: str = Field(min_length=2, max_length=100)


# ==========================================
# WEATHER RESPONSE MODEL
# ==========================================

class WeatherReport(BaseModel):
    status: str
    location: str
    work_type: str
    temperature_c: float
    rainfall_probability_percent: float
    expected_rainfall_mm: float
    wind_speed_kmh: float
    weather_risk: str
    advisory: str
    recommendations: List[str]
    message: str


# ==========================================
# WEATHER-AWARE CONSTRUCTION ASSISTANT
# ==========================================

def generate_weather_advisory(request: WeatherRequest) -> WeatherReport:

    try:
        # --------------------------------------
        # STEP 1: FIND LOCATION COORDINATES
        # --------------------------------------

        geo_response = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={
                "name": request.location,
                "count": 1,
                "language": "en",
                "format": "json"
            },
            timeout=15
        )

        geo_response.raise_for_status()
        geo_data = geo_response.json()

        locations = geo_data.get("results", [])

        if not locations:
            raise ValueError("Location not found. Please enter a valid city.")

        place = locations[0]

        latitude = place["latitude"]
        longitude = place["longitude"]

        location_name = place["name"]

        if place.get("admin1"):
            location_name += ", " + place["admin1"]

        if place.get("country"):
            location_name += ", " + place["country"]

        # --------------------------------------
        # STEP 2: FETCH WEATHER FORECAST
        # --------------------------------------

        weather_response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "precipitation,"
                    "wind_speed_10m,"
                    "weather_code"
                ),
                "hourly": (
                    "temperature_2m,"
                    "precipitation_probability,"
                    "precipitation,"
                    "wind_speed_10m"
                ),
                "forecast_hours": 24,
                "timezone": "auto"
            },
            timeout=20
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data["current"]
        hourly = weather_data["hourly"]

        # --------------------------------------
        # STEP 3: EXTRACT WEATHER VALUES
        # --------------------------------------

        temperature = float(current["temperature_2m"])

        rainfall_probability = max(
            hourly.get("precipitation_probability", [0]) or [0]
        )

        expected_rainfall = sum(
            hourly.get("precipitation", [0]) or [0]
        )

        wind_speed = max(
            hourly.get("wind_speed_10m", [0]) or [0]
        )

        maximum_temperature = max(
            hourly.get("temperature_2m", [temperature]) or [temperature]
        )

        # --------------------------------------
        # STEP 4: ASSESS WEATHER RISK
        # --------------------------------------

        recommendations = []

        risk_points = 0

        if rainfall_probability >= 60 or expected_rainfall >= 5:
            risk_points += 2

        elif rainfall_probability >= 30 or expected_rainfall > 0:
            risk_points += 1

        if wind_speed >= 40:
            risk_points += 2

        elif wind_speed >= 25:
            risk_points += 1

        if maximum_temperature >= 40:
            risk_points += 2

        elif maximum_temperature >= 35:
            risk_points += 1

        if risk_points >= 3:
            weather_risk = "high"

        elif risk_points >= 1:
            weather_risk = "moderate"

        else:
            weather_risk = "low"

        # --------------------------------------
        # STEP 5: CONSTRUCTION RECOMMENDATIONS
        # --------------------------------------

        work = request.work_type.lower()

        if rainfall_probability >= 30 or expected_rainfall > 0:

            recommendations.append(
                "Check site drainage and protect exposed materials from rain."
            )

            if "concrete" in work or "casting" in work:

                recommendations.append(
                    "Review approved concreting procedures and rain protection "
                    "before placing concrete."
                )

            if "excavation" in work or "foundation" in work:

                recommendations.append(
                    "Inspect excavations for water accumulation and soil instability."
                )

            if "painting" in work or "waterproofing" in work:

                recommendations.append(
                    "Check surface moisture and product weather requirements "
                    "before application."
                )

        if wind_speed >= 25:

            recommendations.append(
                "Review wind conditions before crane operations, lifting "
                "and work at height."
            )

        if maximum_temperature >= 35:

            recommendations.append(
                "Provide drinking water, shaded rest breaks and heat-stress monitoring."
            )

        if not recommendations:

            recommendations.append(
                "Continue routine weather monitoring and follow the approved site plan."
            )

        # --------------------------------------
        # STEP 6: GENERATE WEATHER ADVISORY
        # --------------------------------------

        if weather_risk == "high":

            advisory = (
                "High weather risk detected. Review weather-sensitive activities "
                "and consult the site supervisor before proceeding."
            )

        elif weather_risk == "moderate":

            advisory = (
                "Moderate weather risk detected. Apply suitable precautions "
                "and monitor changing weather conditions."
            )

        else:

            advisory = (
                "No major weather warning identified by this preliminary "
                "assessment. Continue normal site monitoring."
            )

        # --------------------------------------
        # STEP 7: RETURN STRUCTURED REPORT
        # --------------------------------------

        return WeatherReport(
            status="success",
            location=location_name,
            work_type=request.work_type,
            temperature_c=temperature,
            rainfall_probability_percent=float(rainfall_probability),
            expected_rainfall_mm=round(float(expected_rainfall), 2),
            wind_speed_kmh=round(float(wind_speed), 2),
            weather_risk=weather_risk,
            advisory=advisory,
            recommendations=recommendations,
            message=(
                "Weather-based preliminary construction advisory using "
                "Open-Meteo forecast data. This is not an automatic "
                "GO/NO-GO decision. Follow official warnings and obtain "
                "site supervisor approval."
            )
        )

    except requests.exceptions.RequestException as error:

        raise ValueError(
            "Unable to retrieve weather information. Check your internet connection "
            "and try again."
        ) from error
