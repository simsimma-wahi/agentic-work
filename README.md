# Agentic Work with CrewAI

A project for building multi-agent systems using CrewAI framework.

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment:**
   ```bash
   cp env.example .env
   # Edit .env with your API key (e.g. OPENAI_API_KEY)
   ```

3. **Project Structure:**
   ```
   .
   ├── agents/          # Agent definitions
   ├── tasks/           # Task definitions
   ├── crews/           # Crew orchestration
   ├── tools/           # Custom tools
   ├── config/          # Configuration files
   └── main.py          # Entry point
   ```

## Quick Start

See `examples/` directory for sample implementations.

## Cursor Rules

This project uses `.cursorrules` to guide AI-assisted development. The rules ensure:
- Proper agent design patterns
- Best practices for task creation
- Optimal crew orchestration
- Error handling and stability

## For colleagues: clone and run

```bash
git clone <repository-url> agentic-work
cd agentic-work
pip install -r requirements.txt
cp env.example .env
# Edit .env and add your OPENAI_API_KEY (or other provider key)
python examples/simple_crew_example.py
```

## Resources

- [CrewAI Documentation](https://docs.crewai.com)
- [CrewAI GitHub](https://github.com/joaomdmoura/crewAI)
