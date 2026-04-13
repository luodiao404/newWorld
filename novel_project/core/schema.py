from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
import uuid

class AttributeChange(BaseModel):
    key: str
    old_value: Any
    new_value: Any
    delta: Any  # 变化值，如 +10, -5

class InteractionEffect(BaseModel):
    """描述一次决定产生的物理影响"""
    attribute_changes: List[AttributeChange] = []
    items_gained: List[str] = []
    items_lost: List[str] = []

class Character(BaseModel):
    name: str
    attributes: Dict[str, Any] = {
        "HP": 100,
        "Money": 1000,
        "Intelligence": 10,
        "Reputation": 0
    }
    inventory: List[str] = []

class WorldInfo(BaseModel):
    theme: str
    background: str
    current_location: str
    world_events: List[str] = [] # 记录世界线的大事件

class HistoryNode(BaseModel):
    turn: int
    user_input: str
    story_text: str
    effects: Optional[InteractionEffect] = None # 这一步产生的属性变化
    timestamp: float

class GameState(BaseModel):
    world_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    character: Character
    world: WorldInfo
    history: List[HistoryNode] = []
    current_turn: int = 0
    available_options: List[str] = []
    is_ended: bool = False

class InteractionResponse(BaseModel):
    story: str
    effects: InteractionEffect
    options: List[str]
    state: GameState
