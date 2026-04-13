from models import GameState, Character, WorldState, PlotLog
from storage import StorageManager

class NovelEngine:
    def __init__(self):
        self.storage = StorageManager()
        self.state: GameState = None

    def start_new_game(self, name: str, background: str):
        # 初始化都市背景（王朝案例）
        char = Character(
            name=name,
            identity="University Freshman",
            background=background,
            personality="Deep, High IQ, Disguised",
            assets=["Custom Laptop", "Black Card"]
        )
        world = WorldState(
            location="Magic City (Shanghai)",
            current_environment="404 Dormitory"
        )
        plot = PlotLog(last_summary="Game Started.")
        
        self.state = GameState(character=char, world=world, plot=plot)
        self.storage.save_game(self.state)
        return "Welcome to Magic City. Your journey begins."

    def process_action(self, user_input: str):
        """
        这里未来应该对接 LLM (大模型) 接口。
        输入：用户选择 + 当前 GameState
        输出：剧情描述 + 新的 GameState 变更
        """
        # 模拟逻辑：每一步增加回合数并保存
        self.state.current_turn += 1
        self.state.plot.events.append(f"Turn {self.state.current_turn}: {user_input}")
        
        # 模拟存档
        self.storage.save_game(self.state)
        
        return {
            "story": f"你选择了：{user_input}。在这个繁华的都市，你的每一步都牵动着暗处的视线...",
            "state": self.state.dict()
        }

    def get_context(self):
        return self.state.dict() if self.state else None
