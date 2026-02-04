# Quick Start Guide

## 1. Initial Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Create .env file (copy from env.example)
cp env.example .env
# Edit .env and add your API key, e.g. OPENAI_API_KEY=your_key_here
```

## 2. Understanding the Structure

### Agents (`agents/`)
Define specialized agents with:
- **Role**: Specific job title (e.g., "Senior Data Analyst")
- **Goal**: What they accomplish
- **Backstory**: Context and expertise

Example:
```python
from crewai import Agent
from config import default_llm

agent = Agent(
    role="Technical Research Specialist",
    goal="Provide accurate technical research",
    backstory="You are an expert in...",
    llm=default_llm
)
```

### Tasks (`tasks/`)
Define what agents should do:
- Clear description with examples
- Expected output format
- Context from previous tasks

Example:
```python
from crewai import Task

task = Task(
    description="Research topic X and provide...",
    agent=my_agent,
    expected_output="Format: JSON. Content: ..."
)
```

### Crews (`crews/`)
Orchestrate agents and tasks:
- Choose process type (sequential, hierarchical)
- Define task order
- Set up dependencies

## 3. Running Your First Crew

```bash
python main.py
```

Or run the example:
```bash
python examples/simple_crew_example.py
```

## 4. Using Cursor Rules

The `.cursorrules` file guides AI assistance:
- When creating agents, Cursor will suggest proper role/goal/backstory
- Task descriptions will be refined for clarity
- Crew structure will follow best practices
- Error handling patterns will be suggested

## 5. Next Steps

1. **Create your first agent** in `agents/your_agent.py`
2. **Define tasks** in `tasks/your_tasks.py`
3. **Build a crew** in `crews/your_crew.py`
4. **Add custom tools** in `tools/` if needed
5. **Iterate and refine** based on results

## Tips

- Start with 2-3 agents maximum
- Use sequential process first
- Test each task independently
- Enable verbose mode during development
- Monitor token usage and costs
