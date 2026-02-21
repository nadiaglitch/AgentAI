# AgentAI - Content Strategy Generator

An AI-powered content strategy agent that generates SEO-friendly
content pillars and FAQs for any niche. Built with LangChain and
Claude.

## How It Works

1. You provide a niche in one sentence
2. The agent searches the web for current trends in that niche
3. It generates 5 content pillars with 4 SEO-friendly FAQs each
4. Results are printed and saved to `research_output.txt`

## Project Structure

```text
AgentAI/
├── main.py             # Agent setup, prompt, and execution
├── tools.py            # Search and file-save tools
├── requirements.txt    # Python dependencies
├── .env                # API keys (not tracked in git)
└── research_output.txt # Generated output (created on first run)
```

## Setup

### 1. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```bash
ANTHROPIC_API_KEY=your-api-key-here
```

### 4. Run the agent

```bash
python3 main.py
```

You will be prompted to enter your niche. The agent will return
structured output with a topic, summary, sources, and tools used.

## Tools

- **DuckDuckGo Search** - Searches the web for real-time niche
  and SEO data
- **Save to File** - Saves structured output to
  `research_output.txt` with timestamps

## Tech Stack

- [LangChain](https://www.langchain.com/) - Agent framework
- [Claude](https://www.anthropic.com/) - LLM (Sonnet 4.6)
- [DuckDuckGo](https://duckduckgo.com/) - Web search
- [Pydantic](https://docs.pydantic.dev/) - Structured output
