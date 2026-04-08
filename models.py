from pydantic import BaseModel, Field
from typing import List, Optional

class GenerateRequest(BaseModel):
    productName: str
    category: str
    description: str
    targetRegion: str
    languages: List[str]
    tone: str
    sensitivity: str

class TargetOutput(BaseModel):
    description: str
    notes: str
    strategy: str
    keywords: List[str]

class GenerateResponse(BaseModel):
    results: dict[str, TargetOutput]
