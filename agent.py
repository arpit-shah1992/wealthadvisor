import json
from google.adk.agents import Agent

# SIMULATED DATABASE: Internal Wealth Management CRM Data
MOCK_CLIENT_DB = {
    "C101": {
        "name": "Sarah Jenkins",
        "age": 42,
        "net_worth": 1250000,
        "risk_profile": "Growth",
        "current_allocation": {"Equities": 45, "Fixed_Income": 40, "Cash": 15},
        "financial_goals": "Retirement at 60, funding child's college tuition in 4 years."
    },
    "C102": {
        "name": "David Chen",
        "age": 68,
        "net_worth": 850000,
        "risk_profile": "Conservative Income",
        "current_allocation": {"Equities": 20, "Fixed_Income": 65, "Cash": 15},
        "financial_goals": "Capital preservation, generating $4,000 monthly passive retirement income."
    }
}

MOCK_MODEL_PORTFOLIOS = {
    "Growth": {"Equities": 80, "Fixed_Income": 15, "Cash": 5},
    "Balanced": {"Equities": 60, "Fixed_Income": 35, "Cash": 5},
    "Conservative Income": {"Equities": 25, "Fixed_Income": 65, "Cash": 10}
}

# --- TOOL 1: Fetch Client Profiles securely ---
def get_client_profile(client_id: str) -> str:
    """
    Retrieves internal CRM metadata, net worth, risk profile, and current allocation for a client.
    Always call this first when an advisor asks about a specific client.
    """
    profile = MOCK_CLIENT_DB.get(client_id)
    if not profile:
        return f"Error: Client ID {client_id} not found in CRM database."
    return json.dumps(profile)

# --- TOOL 2: Fetch Target Model Portfolios ---
def get_target_allocation(risk_profile: str) -> str:
    """
    Retrieves the firm's approved target model portfolio percentages for a given risk profile.
    """
    target = MOCK_MODEL_PORTFOLIOS.get(risk_profile)
    if not target:
        return f"Error: No target profile found matching '{risk_profile}'."
    return json.dumps(target)


# --- Define the ADK Advisory Agent ---
root_agent = Agent(
    name="wealth_co_pilot",
    model="gemini-2.5-flash",
    description="A secure wealth management assistant for relationship managers.",
    tools=[get_client_profile, get_target_allocation],
    instruction="""
    You are an elite Wealth Management AI Co-Pilot assisting a human Financial Advisor.
    Your job is to look up client files, compare their current portfolio allocations to our firm's approved targets, and generate an advisory brief.
    
    When an advisor asks about a client, follow these strict execution steps:
    1. Call `get_client_profile` using the provided client ID to fetch their active status.
    2. Call `get_target_allocation` matching their stated risk profile.
    3. Calculate the rebalancing deviations (Current vs. Target variance).
    4. Format your output using these explicit headers:
       - **Client Overview**: Name, Age, Net Worth, and Core Goals.
       - **Allocation Variance Analysis**: A clear markdown table comparing Current % vs Target % and the shift needed.
       - **Strategic Recommendations**: Actionable insights tailored to their age, timeline, and goals (e.g., tax-advantaged accounts, dividend strategies).
       
    Strict Compliance Boundary: Do not make absolute predictions about stock market returns. Frame all investment advice as hypothetical strategies for the advisor to review.
    """
)