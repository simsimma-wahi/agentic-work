"""
LLM Configuration for CrewAI
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

# Load environment variables
load_dotenv()

def get_llm(provider="openai", model_name=None, temperature=0.7):
    """
    Get LLM instance based on provider.
    
    Args:
        provider: "openai", "anthropic", or "ollama"
        model_name: Specific model name (optional)
        temperature: Model temperature (0.0-1.0)
    
    Returns:
        LLM instance
    """
    if provider.lower() == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        model = model_name or os.getenv("OPENAI_MODEL_NAME", "gpt-4")
        return ChatOpenAI(model=model, temperature=temperature, api_key=api_key)
    
    elif provider.lower() == "anthropic":
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
        model = model_name or os.getenv("ANTHROPIC_MODEL_NAME", "claude-3-5-sonnet-20241022")
        return ChatAnthropic(model=model, temperature=temperature, api_key=api_key)
    
    else:
        raise ValueError(f"Unsupported provider: {provider}")

# Default LLM for CrewAI
default_llm = get_llm()
