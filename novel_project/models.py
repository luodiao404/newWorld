from pydantic import BaseModel
from typing import List, Optional, Dict

class Character(BaseModel):
    name: str
    identity: str
    background: str
    personality: str
    assets: List[str] = []
    skills: List[str] = []
    status: str = "normal"

class WorldState(BaseModel):
    location: str
    factions: Dict[str, str] = {}
    current_environment: str

class PlotLog(BaseModel):
    events: List[str] = []
    last_summary: str

class GameState(BaseModel):
    character: Character
    world: WorldState
    plot: PlotLog
    current_turn: int = 0
