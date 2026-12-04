from app.services.ai.cricket_assistant import ask_cricket_question
from test_data import innings
from test_match_parser import matches


our_team = "Red Wings"

answer = ask_cricket_question(
    "who has second most batting opportunities from the last 12 matches",
    innings,
    matches,
    our_team
)

print(answer)

# from app.services.ai.response_generator import generate_answer
# from app.services.analytics.batting_opportunity_analysis import (
#     get_batting_opportunity_analysis
# )
# from app.models.analytic import BattingOpportunityQuery

# from test_match_parser import matches

# our_team = "Red Wings"

# query = BattingOpportunityQuery(
#     player_name=None,
#     match_count=12
# )

# results = get_batting_opportunity_analysis(
#     matches,
#     our_team,
#     query
# )
# gen_ans = generate_answer(
#         "who has second most batting opportunities from the last 12 matches",
#         results
#     )
# print(gen_ans)
# print("\n--- RAW PYTHON ANALYTICS RESULT ---")

# for player in results:
#     print(
#         player.player_name,
#         player.opportunities
#     )