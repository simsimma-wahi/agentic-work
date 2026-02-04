"""
Simple CrewAI Example
Demonstrates basic agent, task, and crew setup
"""
from crewai import Agent, Task, Crew, Process
from config.llm_config import default_llm

# Define Agents
researcher = Agent(
    role="Research Analyst",
    goal="Conduct thorough research on given topics and provide comprehensive findings",
    backstory="""You are an experienced research analyst with a keen eye for detail.
    You excel at finding reliable sources, synthesizing information, and presenting
    clear, actionable insights. You always verify facts and cite your sources.""",
    verbose=True,
    allow_delegation=False,
    llm=default_llm
)

writer = Agent(
    role="Content Writer",
    goal="Create engaging, well-structured content based on research findings",
    backstory="""You are a skilled content writer who transforms research into
    compelling narratives. You have a talent for making complex topics accessible
    while maintaining accuracy and clarity. Your writing is always well-organized
    and audience-appropriate.""",
    verbose=True,
    allow_delegation=False,
    llm=default_llm
)

# Define Tasks
research_task = Task(
    description="""Research the topic: 'The impact of AI on modern workplaces'.
    Provide a comprehensive analysis including:
    1. Current trends and statistics
    2. Key benefits and challenges
    3. Future predictions
    4. Real-world examples
    
    Format your output as a structured research report.""",
    agent=researcher,
    expected_output="A detailed research report with sections, statistics, and citations"
)

writing_task = Task(
    description="""Based on the research findings, create a well-written article
    (800-1000 words) that:
    1. Introduces the topic engagingly
    2. Presents key findings clearly
    3. Includes relevant examples
    4. Concludes with actionable insights
    
    Make it accessible to a general business audience.""",
    agent=writer,
    expected_output="A complete article in markdown format, 800-1000 words",
    context=[research_task]  # This task depends on research_task
)

# Create Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,  # Tasks run in order
    verbose=True
)

# Run the crew
if __name__ == "__main__":
    print("Starting crew execution...")
    result = crew.kickoff()
    print("\n" + "="*50)
    print("CREW OUTPUT:")
    print("="*50)
    print(result)
