"""
Main entry point for Agentic Work project
"""
from examples.simple_crew_example import crew

if __name__ == "__main__":
    print("🚀 Starting Agentic Work Crew...")
    result = crew.kickoff()
    print("\n✅ Crew execution completed!")
    print("\n" + "="*60)
    print("RESULT:")
    print("="*60)
    print(result)
