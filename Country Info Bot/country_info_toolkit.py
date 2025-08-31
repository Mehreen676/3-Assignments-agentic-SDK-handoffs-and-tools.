from main import MODEL
from agents import AsyncOpenAI, OpenAIChatCompletionsModel, Agent, Runner, function_tool


# ---------------- TOOLS ---------------- #
@function_tool
def get_capital(country: str) -> str:
    """Return the capital of a given country."""
    capitals = {
        "Pakistan": "Islamabad",
        "India": "New Delhi",
        "USA": "Washington, D.C.",
        "China": "Beijing"
    }
    return capitals.get(country, "Unknown")

@function_tool
def get_language(country: str) -> str:
    """Return the main language of a given country."""
    languages = {
        "Pakistan": "Urdu",
        "India": "Hindi",
        "USA": "English",
        "China": "Mandarin"
    }
    return languages.get(country, "Unknown")

@function_tool
def get_population(country: str) -> str:
    """Return the population of a given country."""
    populations = {
        "Pakistan": "240 million",
        "India": "1.4 billion",
        "USA": "331 million",
        "China": "1.41 billion"
    }
    return populations.get(country, "Unknown")

# ---------------- ORCHESTRATOR AGENT ---------------- #
orchestrator_agent = Agent(
    name="Country Info Orchestrator",
    instructions="""
    Tumhe user se country ka naam milega.
    Tum tools ka use karke us country ki capital, language, aur population dhundo.
    Phir ek structured jawab do:
    Country: X
    Capital: Y
    Language: Z
    Population: W
    """,
    model=MODEL,
    tools=[get_capital, get_language, get_population]  # 👈 tools add kiye
)

# ---------------- MAIN ---------------- #
if __name__ == "__main__":
    country = input("Enter a country: ")

    response = Runner.run_sync(
        orchestrator_agent,
        f"Find complete info about {country}"
    )

    print("\n--- Country Info ---")
    print(response.final_output)

