from app.models.opportunity import BattingOpportunityResult
from app.models.utilisation import BattingUtilisationAnalysis

def calculate_utilization_scores(
    results: list[BattingOpportunityResult],
) -> list[BattingUtilisationAnalysis]:

    players_with_opportunities = [player for player in results if player.opportunities > 0]

    if not players_with_opportunities:
        return [
            BattingUtilisationAnalysis(
                player_name= player.player_name,
                opportunities= 0,
                average_position_weight= 0.0,
                runs= 0,
                balls_faced=0,
                strike_rate=0,
                runs_per_opportunity= 0.0,
                output_score=0.0,
                strike_rate_score=0.0,
                opportunity_context_score=0.0,
                utilisation_score=0.0,
                opportunity_details=[]
            )
            for player in results
        ]
    
    max_runs_per_opportunity = max(
        player.runs_per_opportunity
        for player in players_with_opportunities
    )

    max_strike_rate = max(
        player.strike_rate
        for player in players_with_opportunities
    )

    max_position_weight = max(
        player.average_position_weight
        for player in players_with_opportunities
    )

    utilisation_results = []

    for player in results:
        if player.opportunities == 0:
            utilisation_results.append(
                BattingUtilisationAnalysis(
                    player_name=player.player_name,
                    opportunities=0,
                    average_position_weight=0.0,
                    runs=0,
                    balls_faced=0,
                    strike_rate=0.0,
                    runs_per_opportunity=0.0,
                    output_score=0.0,
                    strike_rate_score=0.0,
                    opportunity_context_score=0.0,
                    utilisation_score=0.0,
                    opportunity_details=[],
                )
            )
            continue

        output_score = (
            player.runs_per_opportunity / max_runs_per_opportunity * 100
            if max_runs_per_opportunity > 0
            else 0.0
        )

        strike_rate_score = (
            player.strike_rate / max_strike_rate * 100
            if max_strike_rate > 0
            else 0.0
        )

        opportunity_context_score = (
            player.average_position_weight / max_position_weight * 100
            if max_position_weight > 0
            else 0.0
        )

        utilisation_score = (
            output_score * 0.50 + strike_rate_score * 0.3 + opportunity_context_score * 0.2
        )

        utilisation_results.append(
            BattingUtilisationAnalysis(
                player_name=player.player_name,
                opportunities=player.opportunities,
                average_position_weight=player.average_position_weight,
                runs=player.runs,
                balls_faced=player.balls_faced,
                strike_rate=player.strike_rate,
                runs_per_opportunity=player.runs_per_opportunity,
                output_score=round(output_score, 2),
                strike_rate_score=round(strike_rate_score, 2),
                opportunity_context_score=round(
                    opportunity_context_score,
                    2
                ),
                utilisation_score=round(utilisation_score, 2),
                opportunity_details=player.opportunity_details,
            )
        )

    return utilisation_results