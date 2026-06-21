from services.search_service import search_web
from services.prompt_service import build_research_prompt
from services.llm_service import generate_analysis
from models.schemas import ResearchResponse


def run_research(query: str) -> ResearchResponse:
    search_results = search_web(query)

    if not search_results:
        raise RuntimeError("No search results returned. Try rephrasing your query.")

    prompt = build_research_prompt(query, search_results)
    raw = generate_analysis(prompt)

    try:
        return ResearchResponse(**raw)
    except Exception as e:
        raise RuntimeError(f"AI response did not match expected structure: {e}")
