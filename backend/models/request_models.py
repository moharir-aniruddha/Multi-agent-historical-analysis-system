from pydantic import BaseModel

class HistoricalRequest(BaseModel):
    topic: str