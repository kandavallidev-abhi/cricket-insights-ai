from pydantic import BaseModel

from app.models.opportunity import BattingOpportunityDetail


class BattingUtilisationAnalysis(BaseModel):
    player_name: str

    opportunities: int
    average_position_weight: float

    runs: int
    balls_faced: int
    strike_rate: float
    runs_per_opportunity: float

    output_score: float
    strike_rate_score: float
    opportunity_context_score: float

    utilisation_score: float

    opportunity_details: list[BattingOpportunityDetail]