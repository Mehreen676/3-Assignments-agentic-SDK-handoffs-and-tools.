from decouple import config
from agents import AsyncOpenAI, OpenAIChatCompletionsModel, Agent, Runner



key = config("GEMINI_API_KEY")
base_url = config("BASE_URL")

# Gemini client
gemini_client = AsyncOpenAI(
    api_key=key,
    base_url=base_url,
)

# Model
MODEL = OpenAIChatCompletionsModel(
    openai_client=gemini_client,
    model="gemini-2.5-flash"
)