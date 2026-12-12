
from pydantic import BaseModel
from typing import List


class SafetyReport(BaseModel):
    status: str
    risk_level: str
    hazards: List[str]
    recommendations: List[str]
    message: str


def analyze_safety(description: str) -> SafetyReport:
    text = description.lower()

    hazards = []
    recommendations = []

    if "no helmet" in text or "without helmet" in text:
        hazards.append("Possible missing helmet")
        recommendations.append(
            "Ensure all workers wear approved safety helmets."
        )

    if "no gloves" in text or "without gloves" in text:
        hazards.append("Possible missing hand protection")
        recommendations.append(
            "Provide suitable protective gloves."
        )

    if "open edge" in text or "unprotected edge" in text:
        hazards.append("Possible fall hazard")
        recommendations.append(
            "Install guardrails or suitable fall protection."
        )

    if "exposed wire" in text or "live wire" in text:
        hazards.append("Possible electrical hazard")
        recommendations.append(
            "Isolate the electrical hazard and request inspection."
        )

    if hazards:
        return SafetyReport(
            status="review_required",
            risk_level="high",
            hazards=hazards,
            recommendations=recommendations,
            message="Potential hazards identified from the supplied description. Verify on site."
        )

    return SafetyReport(
        status="no_hazard_reported",
        risk_level="unknown",
        hazards=[],
        recommendations=[
            "Complete a physical site safety inspection."
        ],
        message="No listed hazards were identified in the supplied description. This does not confirm that the site is safe."
    )
