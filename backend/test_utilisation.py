
from test_match_parser import matches

from app.services.analytics.opportunity_analytics import (
    get_batting_opportunities
)

from app.services.analytics.utilisation import (
    calculate_utilization_scores
)

our_team = "Red Wings"

# Step 1: Calculate batting opportunities
opportunity_results = get_batting_opportunities(
    matches,
    our_team
)

# Step 2: Calculate utilisation scores
utilisation_results = calculate_utilization_scores(
    opportunity_results
)

# Step 3: Display results
print("\n--- BATTING UTILISATION RESULTS ---")

for player in utilisation_results:
    print(f"\nPlayer: {player.player_name}")
    print(f"Opportunities: {player.opportunities}")
    print(f"Runs: {player.runs}")
    print(f"Strike Rate: {player.strike_rate}")
    print(f"Runs Per Opportunity: {player.runs_per_opportunity}")

    print(f"Output Score: {player.output_score}")
    print(f"Strike Rate Score: {player.strike_rate_score}")
    print(
        f"Opportunity Context Score: "
        f"{player.opportunity_context_score}"
    )
    print(f"Final Utilisation Score: {player.utilisation_score}")
