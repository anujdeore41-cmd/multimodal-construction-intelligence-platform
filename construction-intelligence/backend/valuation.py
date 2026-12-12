
from pydantic import BaseModel, Field
from typing import List


class ValuationRequest(BaseModel):
    location: str = Field(min_length=2)
    property_type: str
    area_sqft: float = Field(gt=0)
    price_per_sqft: float = Field(gt=0)
    property_age: int = Field(ge=0)


class ValuationReport(BaseModel):
    status: str
    location: str
    property_type: str
    area_sqft: float
    price_per_sqft: float
    base_value: float
    depreciation_percent: float
    estimated_value: float
    recommendations: List[str]
    message: str


def calculate_valuation(request: ValuationRequest) -> ValuationReport:

    base_value = request.area_sqft * request.price_per_sqft

    # Preliminary age-based depreciation assumption
    depreciation_percent = min(request.property_age * 1.0, 30.0)

    depreciation_amount = base_value * (
        depreciation_percent / 100
    )

    estimated_value = base_value - depreciation_amount

    recommendations = [
        "Compare the estimate with recent local property transactions.",
        "Verify the property's legal documents and ownership.",
        "Arrange a professional property inspection.",
        "Consult a local real estate valuation expert."
    ]

    return ValuationReport(
        status="success",
        location=request.location,
        property_type=request.property_type,
        area_sqft=request.area_sqft,
        price_per_sqft=request.price_per_sqft,
        base_value=round(base_value, 2),
        depreciation_percent=depreciation_percent,
        estimated_value=round(estimated_value, 2),
        recommendations=recommendations,
        message="Preliminary mathematical estimate, not a certified market valuation."
    )
