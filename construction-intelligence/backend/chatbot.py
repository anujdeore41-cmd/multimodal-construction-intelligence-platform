
from pydantic import BaseModel, Field
from typing import List


# ==========================================
# CHAT REQUEST MODEL
# ==========================================

class ChatRequest(BaseModel):
    question: str = Field(min_length=3, max_length=2000)


# ==========================================
# CHAT RESPONSE MODEL
# ==========================================

class ChatResponse(BaseModel):
    status: str
    question: str
    answer: str
    recommendations: List[str]
    message: str


# ==========================================
# CONSTRUCTION KNOWLEDGE ASSISTANT
# ==========================================

def generate_chat_response(request: ChatRequest) -> ChatResponse:

    question = request.question.lower()

    answer = ""
    recommendations = []

    # CONCRETE
    if any(word in question for word in ["concrete", "cement", "mix"]):

        answer = (
            "Concrete is a construction material made using cement, "
            "fine aggregate (sand), coarse aggregate and water. "
            "The mix proportions depend on the required concrete grade "
            "and approved mix design."
        )

        recommendations = [
            "Use an approved concrete mix design.",
            "Measure materials accurately.",
            "Ensure proper mixing, placing and compaction.",
            "Follow the specified curing procedure."
        ]

    # FOUNDATION
    elif any(word in question for word in ["foundation", "footing"]):

        answer = (
            "A foundation transfers the load of a building safely "
            "to the supporting soil. Foundation selection depends on "
            "soil conditions, structural loads and site investigation."
        )

        recommendations = [
            "Conduct a suitable soil investigation.",
            "Consult a qualified structural engineer.",
            "Follow approved foundation drawings.",
            "Inspect reinforcement and formwork before concreting."
        ]

    # CONSTRUCTION SAFETY
    elif any(word in question for word in ["safety", "helmet", "ppe", "hazard"]):

        answer = (
            "Construction site safety involves identifying hazards, "
            "using appropriate personal protective equipment (PPE), "
            "maintaining safe access and following approved safety procedures."
        )

        recommendations = [
            "Ensure workers use appropriate PPE.",
            "Inspect tools and equipment regularly.",
            "Provide fall protection where required.",
            "Keep emergency and first-aid arrangements available."
        ]

    # STRUCTURAL CRACKS
    elif any(word in question for word in ["crack", "cracks", "cracking"]):

        answer = (
            "Cracks in concrete or masonry may occur due to shrinkage, "
            "temperature changes, settlement, loading or other causes. "
            "Their significance depends on width, pattern, location and "
            "whether they are changing over time."
        )

        recommendations = [
            "Record the crack location and dimensions.",
            "Monitor whether the crack changes over time.",
            "Avoid assuming the cause from appearance alone.",
            "Arrange a qualified structural engineer's inspection "
            "for significant or growing cracks."
        ]

    # PROJECT PLANNING
    elif any(word in question for word in ["planning", "schedule", "project"]):

        answer = (
            "Construction project planning involves defining the work, "
            "estimating resources, preparing schedules, allocating labour "
            "and materials, and monitoring project progress."
        )

        recommendations = [
            "Define project scope and milestones.",
            "Prepare a realistic construction schedule.",
            "Estimate materials and labour requirements.",
            "Track costs and progress regularly."
        ]

    # MATERIALS
    elif any(word in question for word in ["materials", "bricks", "steel", "sand"]):

        answer = (
            "Common construction materials include cement, sand, "
            "aggregates, bricks, concrete and reinforcement steel. "
            "Material selection depends on structural requirements, "
            "quality specifications and approved designs."
        )

        recommendations = [
            "Purchase materials from reliable suppliers.",
            "Check material quality before use.",
            "Store cement and steel appropriately.",
            "Follow project specifications and applicable standards."
        ]

    # GENERAL FALLBACK
    else:

        answer = (
            "I can help with basic construction topics such as concrete, "
            "foundations, construction safety, structural cracks, "
            "materials and project planning. Please ask a more specific "
            "construction-related question."
        )

        recommendations = [
            "Include the construction activity or material in your question.",
            "Provide relevant project details for a more useful response."
        ]

    return ChatResponse(
        status="success",
        question=request.question,
        answer=answer,
        recommendations=recommendations,
        message=(
            "Preliminary construction knowledge response. "
            "Verify technical decisions with qualified professionals "
            "and approved project specifications."
        )
    )
