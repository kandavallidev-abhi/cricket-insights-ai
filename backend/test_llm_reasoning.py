
from app.services.ai.llm_client import client

analytics_result = """
Vinod Reddy: 2 opportunities
Sandeep Mulpuri: 2 opportunities
S N Vikas: 2 opportunities
Abhi: 2 opportunities
Sai: 2 opportunities
Naveen Kumar: 1 opportunity
Ravi: 1 opportunity
Rakesh: 1 opportunity
Sudheer Reddy: 1 opportunity
Vardhan: 1 opportunity
Kasi Vishwanth Reddy: 1 opportunity
Jd: 0 opportunities
Spanil: 0 opportunities
Sri: 0 opportunities
"""

response = client.responses.create(
    model="gpt-5.6-luna",
    instructions="""
    You are a cricket analytics expert.

    Analyze the complete dataset provided.

    Ranking must be based on DISTINCT numerical values.

    First-most means the highest distinct value.
    Second-most means the second-highest distinct value.
    Third-most means the third-highest distinct value.

    Include every player sharing the requested value.
    Do not confuse player order with ranking.
    """,
    input=f"""
    Question: Who got the second-most batting opportunities?

    Dataset:
    {analytics_result}

    Explain your reasoning briefly and provide the answer.
    """
)

print(response.output_text)
