import json

from app.models.analytic import BattingQuery, BowlingQuery, BattingOpportunityQuery
from app.services.analytics.batting_analytics import get_batting_ranking
from app.services.analytics.bowling_analytics import get_bowling_ranking
from app.services.analytics.batting_opportunity_analysis import get_batting_opportunity_analysis
from app.services.analytics.select_innings import select_innings
from app.services.analytics.utilisation import calculate_utilization_scores


def execute_batting_ranking(
    arguments: str,
    innings,
    our_team: str
):
    arguments_dict = json.loads(arguments)

    query = BattingQuery.model_validate(arguments_dict)

    selected_innings = select_innings(
        innings,
        query.innings_scope
    )

    selected_innings = [
        inning
        for inning in selected_innings
        if inning.batting_team == our_team
    ]

    return get_batting_ranking(
        selected_innings,
        query
    )

def execute_bowling_ranking(
    arguments: str,
    innings,
    our_team: str
): 
    arguments_dict = json.loads(arguments)

    query = BowlingQuery.model_validate(arguments_dict)

    selected_innings = select_innings(
        innings,
        query.innings_scope
    )

    selected_innings = [
        inning
        for inning in selected_innings
        if inning.bowling_team == our_team
    ]

    return get_bowling_ranking(
        selected_innings,
        query
    )

def execute_batting_opportunities(
    arguments: str,
    matches,
    our_team: str
):
    arguments_dict = json.loads(arguments)

    query = BattingOpportunityQuery.model_validate(
        arguments_dict
    )

    return get_batting_opportunity_analysis(
        matches,
        our_team,
        query
    )

def execute_batting_utilisation(
    arguments: str,
    matches,
    our_team: str
):
    arguments_dict = json.loads(arguments)

    query = BattingOpportunityQuery.model_validate(
        arguments_dict
    )

    opportunity_query = BattingOpportunityQuery(
        player_name=None,
        match_count=query.match_count
    )

    opportunity_results = get_batting_opportunity_analysis(
        matches,
        our_team,
        opportunity_query
    )

    utilisation_results = calculate_utilization_scores(
        opportunity_results
    )

    if query.player_name:
        utilisation_results = [
            player
            for player in utilisation_results
            if player.player_name.casefold()
            == query.player_name.casefold()
        ]

    return utilisation_results

def execute_tool(
    tool_name: str,
    arguments: str,
    innings,
    our_team: str,
    matches
):
    if tool_name == "get_batting_ranking":
        return execute_batting_ranking(
            arguments,
            innings,
            our_team
        )

    if tool_name == "get_bowling_ranking":
        return execute_bowling_ranking(
            arguments,
            innings,
            our_team
        )

    if tool_name == "get_batting_opportunity":
        return execute_batting_opportunities(
            arguments,
            matches,
            our_team
        )
    
    if tool_name == "get_batting_utilisation":
        return execute_batting_utilisation(
            arguments,
            matches,
            our_team
        )

    raise ValueError(f"Unknown tool: {tool_name}")