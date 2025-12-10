from fastapi import FastAPI
from datetime import datetime, timezone
from middleware import LoggingMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(LoggingMiddleware)


class TextRequest(BaseModel):
    text: str


class SummaryResponse(BaseModel):
    summary: str
    timestamp: str


@app.post("/summaries", response_model=SummaryResponse)
async def create_summary(request: TextRequest):
    words = request.text.split()
    
    first_10_words = words[:10]
    
    summary = " ".join(first_10_words)
    
    timestamp = datetime.now(timezone.utc).isoformat()
    
    return SummaryResponse(summary=summary, timestamp=timestamp)

