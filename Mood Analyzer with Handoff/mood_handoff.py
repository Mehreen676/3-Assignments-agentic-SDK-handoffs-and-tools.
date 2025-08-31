
from agents import AsyncOpenAI, OpenAIChatCompletionsModel, Agent, Runner

from main import MODEL

# Agent 1: Mood Analyzer
mood_agent = Agent(
    name="Mood Analyzer",
    instructions="""
    Tumhara kaam user ke message se mood nikalna hai.
    Sirf ek word output karo: happy, sad, stressed, angry, neutral.
    """,
    model=MODEL,
)

# Agent 2: Activity Suggester
activity_agent = Agent(
    name="Activity Suggester",
    instructions="""
    Tumhara kaam mood ke hisaab se ek activity suggest karna hai.
    Agar mood sad ya stressed ho to ek helpful activity suggest karo.
    Agar mood happy ya neutral ho to bolo: "That's great! Keep enjoying your mood."
    """,
    model=MODEL,
)

# Main
if __name__ == "__main__":
    user_message = input("User: ")

    # Step 1 → Run Mood Analyzer
    mood_response = Runner.run_sync(mood_agent, user_message)
    mood = mood_response.final_output.strip().lower()
    print("Mood Analyzer Result:", mood)

    # Step 2 → Run Activity Suggester
    activity_response = Runner.run_sync(activity_agent, f"The user is feeling {mood}.")
    print("Activity Suggester:", activity_response.final_output)






                                

