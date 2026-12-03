from fastapi import FastAPI
from src.models import IntegrationEvent
from src.diagnostics import diagnose_event
from src.database import save_event

app = FastAPI()


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/events")
def receive_event(event: IntegrationEvent):
    result = diagnose_event(event)
    event_id = save_event(event)

    if result is not None:
        diagnostic_data = result.model_dump()
    else:
        diagnostic_data = None

    return {
        "message": "Event Received",
        "event_id": event_id,
        "event": event.model_dump(),
        "diagnostic": diagnostic_data
    }