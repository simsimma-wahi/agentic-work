"""
Template for creating new agents
Copy this file and customize for your specific agent
"""
from crewai import Agent
from config import default_llm

# TODO: Customize these fields
agent_name = Agent(
    role="[Specific Role Title - e.g., 'Senior Financial Analyst']",
    goal="[Clear, measurable goal - e.g., 'Analyze financial data and provide investment recommendations']",
    backstory="""[Detailed backstory that acts as system prompt:
    - What is their expertise?
    - What is their approach/style?
    - What is their background?
    - What makes them effective at this role?]
    """,
    verbose=True,  # Set to False in production
    allow_delegation=False,  # Set to True if agent can delegate to others
    llm=default_llm,
    # Optional parameters:
    # tools=[your_tools],  # Only if agent needs tools
    # memory=True,  # Enable if context retention needed
    # max_iter=3,  # Prevent infinite loops
    # max_retry_limit=2,  # Retry failed operations
    # expertise_level="intermediate"  # novice, intermediate, or expert
)
