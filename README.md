# Shopping Research Assistant

An AI-powered product research tool. Enter a shopping query, and it searches the web, analyzes the results with an LLM, and returns a structured comparison of top product options — pros, cons, price ranges, and a final recommendation, all grounded in cited sources.

## How it works

1. **Search** — [Tavily](https://tavily.com) searches the web for your query and returns up to 7 relevant results.
2. **Prompt** — The search results are compiled into a structured prompt instructing the LLM to analyze strictly from the provided sources (no invented products, prices, or features).
3. **Analyze** — OpenAI (`gpt-4.1-mini`) returns a JSON object with a summary, ranked product recommendations, and a final verdict.
4. **Validate** — The response is parsed into Pydantic models (`ResearchResponse`, `ProductRecommendation`) to guarantee structure.
5. **Display** — A Streamlit UI renders the summary, product cards, final recommendation, and source links.

## Tech stack

- [Streamlit](https://streamlit.io) — UI
- [OpenAI API](https://platform.openai.com) — analysis and structured output
- [Tavily](https://tavily.com) — web search
- [Pydantic](https://docs.pydantic.dev) — response validation

## Project structure

```
app.py                          # Streamlit UI and entry point
models/
  schemas.py                    # ProductRecommendation, ResearchResponse models
services/
  search_service.py             # Tavily web search
  prompt_service.py             # Builds the research prompt from search results
  llm_service.py                # Calls OpenAI, parses JSON response
  research_service.py           # Orchestrates search → prompt → LLM → validation
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root with your API keys:
   ```
   OPENAI_API_KEY=your-openai-api-key
   TAVILY_API_KEY=your-tavily-api-key
   ```

3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Usage

Enter a query describing what you want researched (e.g. "best noise-cancelling headphones under $200") and click **Research**. The app returns:

- A summary of findings
- Top 3–5 recommended products with pros, cons, price range, and who each is best for
- A final overall recommendation
- The source links the analysis was based on

## Notes

- All product claims are restricted to what's found in the search results — the LLM is instructed not to invent products, prices, or features.
- `.env` is gitignored; never commit API keys.
