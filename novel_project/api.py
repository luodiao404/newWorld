from fastapi import FastAPI, HTTPException
from engine import NovelEngine
from pydantic import BaseModel

app = FastAPI()
engine = NovelEngine()

class ActionRequest(BaseModel):
    action: str

@app.post("/start")
async def start_game():
    msg = engine.start_new_game("王朝", "川渝太子爷")
    return {"message": msg, "state": engine.get_context()}

@app.post("/action")
async def take_action(request: ActionRequest):
    if not engine.state:
        raise HTTPException(status_code=400, detail="Game not started")
    result = engine.process_action(request.action)
    return result

@app.get("/status")
async def get_status():
    return engine.get_context()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
