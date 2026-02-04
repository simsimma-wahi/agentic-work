"""
Template for creating new tasks
Copy this file and customize for your specific task
"""
from crewai import Task

# TODO: Customize these fields
task_name = Task(
    description="""[Detailed task description with:
    - Clear instructions
    - Examples if helpful
    - Specific requirements
    - Format expectations]
    
    Example format:
    "Research [topic] and provide:
    1. [Requirement 1]
    2. [Requirement 2]
    3. [Requirement 3]
    
    Include specific details about [aspect] and ensure [quality criteria]."
    """,
    agent=your_agent,  # Reference to the agent assigned to this task
    expected_output="""[Clear output specification:
    Format: [JSON/Markdown/Text/etc.]
    Content: [What should be included]
    Length: [If applicable]
    Structure: [If applicable]]
    
    Example:
    "A structured report in markdown format containing:
    - Executive summary (2-3 paragraphs)
    - Key findings (bulleted list)
    - Recommendations (numbered list)
    - Conclusion (1 paragraph)"
    """,
    # Optional parameters:
    # context=[previous_task1, previous_task2],  # Tasks this depends on
    # output_file="path/to/output.json",  # Save output to file
    # async_execution=True,  # Run in parallel if independent
)
