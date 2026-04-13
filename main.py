from dotenv import load_dotenv
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions

load_dotenv(override=True)

PROMPT = """
Make a vanilla HTML + JS + CSS website for a Todo List. Write the code to files in the current directory, use doubao-seed.html as file name.
"""


TOOLS = ["Read", "Write", "Edit", "Bash", "Glob", "Grep", "AskUserQuestion"]

# This is irrelevant, put any anthropic compatible model here
# MODEL="claude-opus-4-6"
MODEL = "claude-sonnet-4-6"


async def main():
    options = ClaudeAgentOptions(allowed_tools=TOOLS, model=MODEL)
    async for message in query(prompt=PROMPT, options=options):
        print(message)


asyncio.run(main())
