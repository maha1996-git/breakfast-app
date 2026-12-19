import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# 1. Load OPENAI_API_KEY from .env (never hard-coded)
load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is missing. Check your .env file.")

# 2. Initialize LangChain's ChatOpenAI
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=1.0,  # Try 0.0 to see more consistent outputs
)

# 3. Pin the exact format in the prompt
prompt = (
    "Give me exactly 5 healthy breakfast ideas. "
    "Avoid clichés like plain oatmeal, smoothies, and avocado toast. "
    "Format: numbered list (1. to 5.), one line each, no preamble, no closing text."
)

# 4. Call invoke() and print only the text (.content), not the AIMessage object
response = llm.invoke([HumanMessage(content=prompt)])
print(response.content)