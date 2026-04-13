import time
from typing import List, Dict, Any, Tuple
from .schema import GameState, InteractionResponse, HistoryNode, InteractionEffect, AttributeChange

class AttributeManager:
    """属性管理工具：处理属性的增减，并生成变化报告"""
    @staticmethod
    def modify(state: GameState, changes: Dict[str, Any]) -> List[AttributeChange]:
        reports = []
        for key, delta in changes.items():
            if key in state.character.attributes:
                old_val = state.character.attributes[key]
                new_val = old_val + delta
                # 限制最小值，比如HP不能小于0
                if key == "HP":
                    new_val = max(0, new_val)
                state.character.attributes[key] = new_val
                reports.append(AttributeChange(key=key, old_value=old_val, new_value=new_val, delta=delta))
        return reports

class InferenceEngine:
    """核心推演逻辑：将用户的决定转化为世界线变化"""
    def __init__(self, persistence_manager):
        self.pm = persistence_manager

    def process_action(self, world_id: str, user_input: str) -> InteractionResponse:
        state = self.pm.load(world_id)
        if not state or state.is_ended:
            raise ValueError("Invalid world_id or game ended")

        # 1. 初始化影响记录器
        effect = InteractionEffect()
        
        # 2. 模拟深层推演逻辑 (未来可由LLM生成这些决策数据)
        story_text, attr_deltas, items_in, items_out = self._simulate_outcome(state, user_input)
        
        # 3. 应用属性变化
        effect.attribute_changes = AttributeManager.modify(state, attr_deltas)
        effect.items_gained = items_in
        effect.items_lost = items_out
        
        # 4. 如果HP归零，触发结束逻辑
        if state.character.attributes.get("HP", 0) <= 0:
            state.is_ended = True
            story_text += " [结局：你已力竭，故事告一段落。]"

        # 5. 基于新属性生成动态选项
        # 比如：如果金钱 > 5000，增加一个“收购企业”的选项
        options = self._generate_dynamic_options(state)

        # 6. 更新并保存状态
        state.current_turn += 1
        node = HistoryNode(
            turn=state.current_turn,
            user_input=user_input,
            story_text=story_text,
            effects=effect,
            timestamp=time.time()
        )
        state.history.append(node)
        state.available_options = options
        
        self.pm.save(state)
        
        return InteractionResponse(story=story_text, effects=effect, options=options, state=state)

    def _simulate_outcome(self, state: GameState, user_input: str) -> Tuple[str, Dict, List, List]:
        """
        深层推演逻辑函数。
        根据当前状态 (state) 和输入 (user_input) 决定物理结果。
        """
        story = ""
        deltas = {}
        items_in = []
        items_out = []

        # 模拟：关键词匹配推演（实际部署可替换为 LLM 解析结果）
        if "金" in user_input or "钱" in user_input:
            story = "你参与了一场金钱博弈。在这一轮中，你通过老辣的手法获得了丰厚的收益。"
            deltas = {"Money": 500, "Reputation": 10}
        elif "斗" in user_input or "打" in user_input:
            story = "冲突爆发了！你凭借矫健的身手击退了敌人，但自身也受了些轻伤。"
            deltas = {"HP": -20, "Reputation": 5}
        elif "学姐" in user_input:
            story = "你与苏若学姐交换了情报，通过她的引荐，你接触到了更高层的圈子。"
            deltas = {"Intelligence": 2, "Reputation": 20}
        else:
            story = f"你选择了{user_input}。时间在流逝，你在魔都的脚步愈发稳健。"
            deltas = {"Money": -100} # 日常开销

        return story, deltas, items_in, items_out

    def _generate_dynamic_options(self, state: GameState) -> List[str]:
        """基于属性值动态生成选项"""
        options = ["继续探索", "休息整顿"]
        
        money = state.character.attributes.get("Money", 0)
        reputation = state.character.attributes.get("Reputation", 0)

        if money > 2000:
            options.append("大肆挥霍 (提高声望)")
        if reputation > 50:
            options.append("动用家族背景 (解决麻烦)")
        
        options.append("自定义决定...")
        return options
