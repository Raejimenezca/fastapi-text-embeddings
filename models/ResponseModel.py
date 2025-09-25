from pydantic import BaseModel

class ResponseModel(BaseModel):
    status: str
    code: int
    message: str