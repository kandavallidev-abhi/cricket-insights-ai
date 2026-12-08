from app.models.match import Match
from app.models.opportunity import BattingOpportunityResult, BattingOpportunityDetail


def get_batting_opportunities(
    matches: list[Match],
    team_name: str
) -> list[BattingOpportunityResult]:

    player_stats = {}
    player_name_lookup = {}

    for match in matches:

        # Initialize every squad player
        for player in match.players:

            normalized_name = player.player_name.casefold()
            player_name_lookup[normalized_name] = player.player_name

            if player.player_name not in player_stats:
                player_stats[player.player_name] = {
                    "opportunities": 0,
                    "regular_opportunities": 0,
                    "super_over_opportunities": 0,
                    "batting_positions": {},
                    "total_position_weight": 0.0,
                    "runs": 0,
                    "balls_faced": 0,
                    "opportunity_details": []
                }

        team_size = len(match.players)

        for inning in match.innings:

            if inning.batting_team != team_name:
                continue

            for batting in inning.batting:

                normalized_name = batting.player_name.casefold()

                matched_name = player_name_lookup.get(normalized_name)

                if matched_name is None:
                    continue
                
                stats = player_stats[matched_name]

                stats["opportunities"] += 1
                stats["runs"] += batting.runs
                stats["balls_faced"] += batting.balls_faced

                if inning.innings_type.value == "regular":

                    stats["regular_opportunities"] += 1

                    position = batting.batting_position
                    position_weight = None

                    if position is not None:
                        stats["batting_positions"][position] = (
                            stats["batting_positions"].get(position, 0) + 1
                        )

                        position_weight = (
                            team_size - position + 1
                        ) / team_size

                        stats["total_position_weight"] += position_weight
                    
                    stats["opportunity_details"].append(
                        BattingOpportunityDetail(
                            match_date=match.match_date,
                            batting_position=position,
                            position_weight=position_weight,
                            innings_type=inning.innings_type,
                            runs=batting.runs,
                            balls_faced=batting.balls_faced,
                            strike_rate=batting.strike_rate
                        )
                    )

                elif inning.innings_type.value == "super_over":

                    stats["super_over_opportunities"] += 1

                    stats["opportunity_details"].append(
                        BattingOpportunityDetail(
                            match_date=match.match_date,
                            batting_position=None,
                            position_weight=None,
                            innings_type=inning.innings_type,
                            runs=batting.runs,
                            balls_faced=batting.balls_faced,
                            strike_rate=batting.strike_rate
                        )
                    )

                

    results = []

    for player_name, stats in player_stats.items():

        if stats["balls_faced"] > 0:
            strike_rate = (
                stats["runs"] / stats["balls_faced"]
            ) * 100
        else:
            strike_rate = 0.0

        if stats["regular_opportunities"] > 0:
            average_position_weight = (
                stats["total_position_weight"]
                / stats["regular_opportunities"]
            )
        else:
            average_position_weight = 0.0

        if stats["opportunities"] > 0:
            runs_per_opportunity = stats["runs"] / stats["opportunities"]
        else:
            runs_per_opportunity = 0.0

        results.append(
            BattingOpportunityResult(
                player_name=player_name,
                opportunities=stats["opportunities"],
                regular_opportunities=stats["regular_opportunities"],
                super_over_opportunities=stats["super_over_opportunities"],
                batting_positions=stats["batting_positions"],
                total_position_weight=stats["total_position_weight"],
                average_position_weight=average_position_weight,
                runs=stats["runs"],
                balls_faced=stats["balls_faced"],
                strike_rate=strike_rate,
                runs_per_opportunity=runs_per_opportunity,
                opportunity_details=stats["opportunity_details"]
            )
        )

    return results