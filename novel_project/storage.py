import json
import os
from models import GameState

class StorageManager:
    def __init__(self, save_dir=".saves"):
        self.save_dir = save_dir
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)

    def save_game(self, state: GameState, slot_name="default"):
        file_path = os.path.join(self.save_dir, f"{slot_name}.json")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(state.json(ensure_ascii=False, indent=4))
        return True

    def load_game(self, slot_name="default") -> Optional[GameState]:
        file_path = os.path.join(self.save_dir, f"{slot_name}.json")
        if not os.path.exists(file_path):
            return None
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return GameState.parse_obj(data)
