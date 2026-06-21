from pydantic import BaseModel
from typing import List


class ProductRecommendation(BaseModel):
    name: str
    price_range: str
    pros: List[str]
    cons: List[str]
    best_for: str


class ResearchResponse(BaseModel):
    summary: str
    top_products: List[ProductRecommendation]
    final_recommendation: str
    sources: List[str]
