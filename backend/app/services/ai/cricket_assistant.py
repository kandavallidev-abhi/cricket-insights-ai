
from app.services.ai.llm_client import client
from app.services.ai.tools import (
    batting_ranking_tool,
    bowling_ranking_tool,
    batting_opportunity_tool,
    batting_utilisation_tool
)
from app.services.ai.tool_executor import execute_tool


TOOLS = [
    batting_ranking_tool,
    bowling_ranking_tool,
    batting_opportunity_tool,
    batting_utilisation_tool
]


CRICKET_INSTRUCTIONS = """
You are an expert cricket analytics assistant.

Your responsibilities:
- Understand the user's cricket-related questions.
- Select the appropriate analytics tool.
- Use the returned analytics results to answer questions.
- Never invent players, statistics, or match information.

Tool selection guidelines:

- Use get_batting_ranking for batting metrics such as runs,
  strike rate, fours, sixes, boundaries and runs without boundaries.

- Use get_bowling_ranking for bowling metrics such as wickets,
  economy, overs, dot balls and runs conceded.

- Use get_batting_opportunity when users ask about batting
  appearances, number of opportunities, batting positions,
  or opportunity distribution.

- Use get_batting_utilisation when users ask about batting
  effectiveness, utilisation scores, or how effectively
  players use their batting opportunities.

- Do not confuse batting opportunity rankings with
  batting utilisation rankings.

Ranking rules:
- Most means the highest distinct numerical value.
- Second-most means the second-highest distinct numerical value.
- Third-most means the third-highest distinct numerical value.
- Do not confuse a player's position in a list with their ranking.
- Include every player tied at the requested ranking.
- Base answers only on the verified analytics results.

For batting opportunity rankings:
- Rank players using their opportunity counts.
- Identify distinct opportunity values before interpreting ranking positions.
- If the second-highest distinct value is 1, players with 1 opportunity
  are second-most, even if multiple players have 2 opportunities.

For batting utilisation rankings:
- Rank players using their utilisation_score.
- Higher utilisation scores indicate better relative utilisation.
- Do not calculate or modify utilisation scores yourself.
- Include every player tied at the requested ranking.
- When explaining individual player utilisation, use the
  returned component scores and statistics.
"""



def ask_cricket_question(
    question: str,
    innings,
    matches,
    our_team: str
) -> str:

    response = client.responses.create(
        model="gpt-5.6-luna",
        instructions=CRICKET_INSTRUCTIONS,
        input=question,
        tools=TOOLS
    )

    while True:

        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        if not function_calls:
            return response.output_text

        tool_outputs = []

        for item in function_calls:

            result = execute_tool(
                item.name,
                item.arguments,
                innings,
                our_team,
                matches
            )


            tool_outputs.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": str(result)
            })

        response = client.responses.create(
            model="gpt-5.6-luna",
            previous_response_id=response.id,
            input=tool_outputs,
            tools=TOOLS
        )
