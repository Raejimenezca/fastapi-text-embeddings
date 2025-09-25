from pydantic import BaseModel
from typing import List

class Body(BaseModel):
    embeddings: List[str]

class RequestModel(BaseModel):
    body: Body