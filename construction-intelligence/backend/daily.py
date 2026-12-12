
from pydantic import BaseModel, Field
from typing import List


class DailyRequest(BaseModel):
    project_name: str = Field(min_length=2)
    work_type: str = Field(min_length=2)
    number_of_workers: int = Field(ge=1)
    work_hours: float = Field(gt=0, le=24)
    weather_condition: str


class DailyReport(BaseModel):
    status: str
    project_name: str
    daily_tasks: List[str]
    workforce_summary: str
    materials_checklist: List[str]
    equipment_checklist: List[str]
    safety_checklist: List[str]
    recommendations: List[str]
    message: str


def generate_daily_plan(request: DailyRequest) -> DailyReport:

    work = request.work_type.lower()
    weather = request.weather_condition.lower()

    daily_tasks = []
    materials = []
    equipment = []

    if "concrete" in work or "casting" in work:
        daily_tasks = [
            "Inspect formwork and reinforcement before concreting.",
            "Verify concrete mix and delivery records.",
            "Place and compact concrete as per approved method.",
            "Arrange curing and record the completed work."
        ]

        materials = [
            "Cement",
            "Sand",
            "Aggregates",
            "Reinforcement steel",
            "Water"
        ]

        equipment = [
            "Concrete mixer or approved supply arrangement",
            "Concrete vibrator",
            "Wheelbarrows",
            "Measuring tools"
        ]

    elif "brick" in work or "masonry" in work:
        daily_tasks = [
            "Check layout and wall alignment.",
            "Prepare mortar according to specifications.",
            "Complete masonry work in approved sequence.",
            "Check level, plumb and joint consistency."
        ]

        materials = [
            "Bricks or blocks",
            "Cement",
            "Sand",
            "Water"
        ]

        equipment = [
            "Masonry trowel",
            "Spirit level",
            "Plumb bob",
            "Measuring tape"
        ]

    else:
        daily_tasks = [
            "Inspect the work area before starting.",
            f"Carry out planned {request.work_type} activities.",
            "Monitor work quality and progress.",
            "Record completed work and pending activities."
        ]

        materials = [
            "Verify materials against the approved work plan."
        ]

        equipment = [
            "Check required tools and equipment before starting."
        ]

    safety_checklist = [
        "Ensure workers use appropriate PPE.",
        "Inspect tools and equipment before use.",
        "Keep walkways and work areas clear.",
        "Provide access to first-aid facilities.",
        "Conduct a site safety briefing."
    ]

    recommendations = [
        "Record daily labour attendance.",
        "Track material consumption.",
        "Document completed and pending work.",
        "Report hazards to the site supervisor."
    ]

    if any(word in weather for word in ["rain", "storm", "heavy rain"]):
        recommendations.append(
            "Review drainage, electrical safety and weather-sensitive activities before proceeding."
        )

    if any(word in weather for word in ["extreme heat", "hot", "heatwave"]):
        recommendations.append(
            "Provide drinking water, shaded rest breaks and heat-stress monitoring."
        )

    return DailyReport(
        status="success",
        project_name=request.project_name,
        daily_tasks=daily_tasks,
        workforce_summary=(
            f"{request.number_of_workers} workers scheduled "
            f"for {request.work_hours} hours."
        ),
        materials_checklist=materials,
        equipment_checklist=equipment,
        safety_checklist=safety_checklist,
        recommendations=recommendations,
        message="Preliminary daily work plan. Confirm activities and safety requirements with the site supervisor."
    )
