from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_agent
from tools import search_tool, save_tool, save_to_md

load_dotenv()


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


llm1 = ChatAnthropic(model="claude-sonnet-4-6")

system_prompt = """\
You are an expert Content Strategist \
specializing in niche content planning, SEO, \
and audience engagement.

The user will provide a niche in one sentence. \
Your task is to:
1. Identify 5 content pillars relevant to \
that niche.
2. Under each content pillar, provide 4 \
SEO-friendly frequently asked questions (FAQs) \
that target high-search-intent keywords.

Requirements:
- Each content pillar should represent a \
distinct subtopic within the niche.
- Each FAQ should be phrased as a natural \
question people would type into a search \
engine.
- Prioritize questions with clear search \
intent (informational or transactional).
- Keep questions specific and actionable, \
not generic."""

tools = [search_tool, save_tool]
agent = create_agent(
    model=llm1,
    tools=tools,
    system_prompt=system_prompt,
    response_format=ResearchResponse,
)

query = input("What is your niche? ")
response = agent.invoke(
    {"messages": [("user", query)]}
)
result = response["structured_response"]
print(result)
save_to_md(**result.model_dump())
