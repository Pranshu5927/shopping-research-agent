def build_research_prompt(query: str, search_results: list) -> str:
    sources_block = ""
    for i, r in enumerate(search_results, 1):
        sources_block += (
            f"\n[Source {i}]\n"
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Content: {r['content']}\n"
        )

    return f"""You are an expert product research analyst. Your job is to analyze the search results below and produce structured recommendations.

User Query: {query}

Search Results:
{sources_block}

Instructions:
1. Analyze the search data objectively.
2. Identify the top 3-5 products or options relevant to the query.
3. Return ONLY a valid JSON object — no markdown, no code blocks, no extra text.
4. Base all claims strictly on the provided search results. Do not invent products, prices, or features.
5. Keep pros and cons balanced and factual.

Required JSON structure:
{{
    "summary": "2-3 sentence overview of findings",
    "top_products": [
        {{
            "name": "Product name",
            "price_range": "Price or price range",
            "pros": ["Pro 1", "Pro 2", "Pro 3"],
            "cons": ["Con 1", "Con 2"],
            "best_for": "Who this is best suited for"
        }}
    ],
    "final_recommendation": "Concise overall recommendation",
    "sources": ["url1", "url2"]
}}"""
