
from pydantic import BaseModel
from typing import List


class CrackReport(BaseModel):
    status: str
    crack_type: str
    severity: str
    possible_causes: List[str]
    recommendations: List[str]
    message: str


def analyze_crack(description: str) -> CrackReport:

    text = description.lower()

    crack_type = "Unclassified crack"
    severity = "unknown"
    causes = []
    recommendations = []

    if "hairline" in text or "fine crack" in text:
        crack_type = "Hairline crack"
        severity = "low"
        causes = [
            "Possible surface shrinkage",
            "Possible minor plaster movement"
        ]
        recommendations = [
            "Monitor the crack for changes.",
            "Document its width and location."
        ]

    elif "diagonal" in text:
        crack_type = "Diagonal crack"
        severity = "moderate"
        causes = [
            "Possible structural movement",
            "Possible differential settlement"
        ]
        recommendations = [
            "Arrange an inspection by a qualified structural engineer.",
            "Monitor crack width and progression."
        ]

    elif "wide" in text or "deep" in text or "large crack" in text:
        crack_type = "Wide or deep crack"
        severity = "high"
        causes = [
            "Possible structural distress",
            "Possible excessive loading or movement"
        ]
        recommendations = [
            "Arrange an urgent structural engineering inspection.",
            "Restrict access to potentially unsafe areas until assessed."
        ]

    else:
        recommendations = [
            "Record the crack location and appearance.",
            "Arrange an inspection by a qualified professional."
        ]

    return CrackReport(
        status="review_required",
        crack_type=crack_type,
        severity=severity,
        possible_causes=causes,
        recommendations=recommendations,
        message="This is a preliminary description-based assessment, not a structural safety diagnosis."
    )
