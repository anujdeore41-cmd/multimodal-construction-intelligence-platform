
from pydantic import BaseModel, Field
from typing import List


class PlanningRequest(BaseModel):
    area_sqft: float = Field(gt=0)
    floors: int = Field(ge=1, le=100)
    construction_type: str
    budget: float = Field(gt=0)


class PlanningReport(BaseModel):
    status: str
    total_area_sqft: float
    estimated_cement_bags: int
    estimated_steel_kg: float
    estimated_bricks: int
    estimated_material_cost: float
    estimated_total_cost: float
    estimated_duration_months: int
    budget_status: str
    recommendations: List[str]
    message: str


def generate_project_plan(request: PlanningRequest) -> PlanningReport:

    total_area = request.area_sqft * request.floors

    # Illustrative preliminary estimation assumptions
    cement_per_sqft = 0.40
    steel_per_sqft = 4.0
    bricks_per_sqft = 8.0

    cement_bags = round(total_area * cement_per_sqft)
    steel_kg = round(total_area * steel_per_sqft, 2)
    bricks = round(total_area * bricks_per_sqft)

    # Illustrative material rates in INR
    cement_rate = 400
    steel_rate = 65
    brick_rate = 10

    material_cost = (
        cement_bags * cement_rate
        + steel_kg * steel_rate
        + bricks * brick_rate
    )

    estimated_total_cost = material_cost * 2.0

    # Simplified duration assumption
    duration_months = max(3, round(total_area / 1000))

    budget_status = (
        "within_budget"
        if estimated_total_cost <= request.budget
        else "budget_exceeded"
    )

    recommendations = [
        "Confirm quantities with a qualified civil engineer.",
        "Obtain current local supplier quotations.",
        "Prepare a detailed construction schedule.",
        "Keep a contingency reserve for unexpected expenses."
    ]

    if budget_status == "budget_exceeded":
        recommendations.append(
            "Review the project scope and budget before construction."
        )

    return PlanningReport(
        status="success",
        total_area_sqft=round(total_area, 2),
        estimated_cement_bags=cement_bags,
        estimated_steel_kg=steel_kg,
        estimated_bricks=bricks,
        estimated_material_cost=round(material_cost, 2),
        estimated_total_cost=round(estimated_total_cost, 2),
        estimated_duration_months=duration_months,
        budget_status=budget_status,
        recommendations=recommendations,
        message="Preliminary planning estimate using illustrative assumptions. Not a construction-ready bill of quantities or engineering design."
    )
