
from agents import AsyncOpenAI, OpenAIChatCompletionsModel, Agent, Runner

from main import MODEL

# Agent define
agent = Agent(
    name="Smart Store Agent",
    instructions="""
    Tum ek Smart Store Agent ho.
    Tumhara kaam user ki need samajhna aur uske liye best product suggest karna hai.
    Har product suggestion ke sath chhoti si explanation do ke ye kyun useful hai.
    Example:
    User: I have a headache
    Agent: I suggest 'Paracetamol'. Ye headache kam karta hai aur relief deta hai.
    """,
    model=MODEL,
)

# Test Run
if __name__ == "__main__":
    response = Runner.run_sync(
        agent,
        "I have a headache, suggest me something."
    )
    print("Agent:", response.final_output)
