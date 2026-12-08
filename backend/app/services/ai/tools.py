from app.models.analytic import BattingQuery, BowlingQuery, BattingOpportunityQuery

batting_schema = BattingQuery.model_json_schema()
batting_schema["additionalProperties"] = False

batting_ranking_tool = {
    "type": "function",
    "name": "get_batting_ranking",
    "description": (
        "Get the batting ranking for the team based on a batting metric, "
        "ranking positions, and innings scope"
    ),
    "parameters": batting_schema,
    "strict": True
}

bowling_schema = BowlingQuery.model_json_schema()
bowling_schema["additionalProperties"] = False

bowling_ranking_tool = {
    "type": "function",
    "name": "get_bowling_ranking",
    "description": (
        "Get the bowling ranking for the team based on a bowling metric, "
        "ranking positions, and innings scope"
    ),
    "parameters": bowling_schema,
    "strict": True
}

batting_opp_schema = BattingOpportunityQuery.model_json_schema()
batting_opp_schema["additionalProperties"] = False
batting_opp_schema["required"] = ["player_name", "match_count"]


batting_opportunity_tool = {
    "type": "function",
    "name": "get_batting_opportunity",
    "description": (
        "Analyze batting opportunities for players in the team. "

        "Use this tool when the user asks about: "
        "player batting appearances, total batting opportunities, "
        "batting positions, opportunity distribution, or player rankings "
        "based on batting opportunities. "

        "A batting opportunity means an actual batting appearance "
        "in an innings. Include both regular innings and Super Overs "
        "in total opportunities. "

        "The tool returns opportunity counts for players. "
        "Use the returned data to answer ranking questions. "

        "IMPORTANT RANKING INSTRUCTIONS: "
        "'Most' or 'first-most' means the highest distinct opportunity count. "
        "'Second-most' means the second-highest distinct opportunity count. "
        "'Third-most' means the third-highest distinct opportunity count. "
        "Rank by distinct numerical opportunity counts, not by player "
        "position in the returned list. "

        "If multiple players share the requested opportunity count, "
        "include every tied player. Do not arbitrarily select one player. "

        "Do not confuse the second player in the list with the "
        "player having the second-highest opportunity count. "

        "If the requested ranking level does not exist in the data, "
        "explain that clearly instead of inventing a result."
    ),
    "parameters": batting_opp_schema,
    "strict": True
}

batting_utilisation_schema = BattingOpportunityQuery.model_json_schema()
batting_utilisation_schema["additionalProperties"] = False
batting_utilisation_schema["required"] = ["player_name", "match_count"]

batting_utilisation_tool = {
    "type": "function",
    "name": "get_batting_utilisation",
    "description": (
        "Analyze batting utilisation scores for team players. "
        "Use this tool when users ask about effective batters, "
        "utilisation rankings, or how well players use their batting opportunities. "
        "Higher utilisation scores indicate better relative performance. "
        "Use the returned scores for ranking. "
        "Do not calculate utilisation scores yourself."
    ),
    "parameters": batting_utilisation_schema,
    "strict": True
}