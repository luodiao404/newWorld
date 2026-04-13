from sqlalchemy.orm import Session
from .database import SessionLocal, GameSaveModel, User
from .schema import GameState
from typing import Optional, List

class PersistenceManager:
    def __init__(self):
        self.db: Session = SessionLocal()

    def create_user(self, username, hashed_password):
        user = User(username=username, hashed_password=hashed_password)
        self.db.add(user)
        self.db.commit()
        return user

    def get_user(self, username):
        return self.db.query(User).filter(User.username == username).first()

    def set_active_world(self, user_id, world_id):
        """核心：设置当前用户的活动世界"""
        user = self.db.query(User).filter(User.id == user_id).first()
        if user:
            user.active_world_id = world_id
            self.db.commit()

    def save_for_user(self, user_id: int, state: GameState):
        """保存世界并将其绑定给用户"""
        state_data = state.json(ensure_ascii=False)
        db_record = self.db.query(GameSaveModel).filter(
            GameSaveModel.world_id == state.world_id,
            GameSaveModel.user_id == user_id
        ).first()
        
        if db_record:
            db_record.current_turn = state.current_turn
            db_record.state_json = state_data
        else:
            new_record = GameSaveModel(
                world_id=state.world_id,
                user_id=user_id,
                name=state.character.name,
                theme=state.world.theme,
                state_json=state_data
            )
            self.db.add(new_record)
        
        self.db.commit()
        return state.world_id

    def load_for_user(self, user_id: int, world_id: str) -> Optional[GameState]:
        """只有本人才能加载自己的世界"""
        db_record = self.db.query(GameSaveModel).filter(
            GameSaveModel.world_id == world_id,
            GameSaveModel.user_id == user_id
        ).first()
        if not db_record:
            return None
        return GameState.parse_raw(db_record.state_json)

    def list_user_worlds(self, user_id: int):
        """列出该用户下的所有世界存档"""
        records = self.db.query(GameSaveModel).filter(GameSaveModel.user_id == user_id).all()
        return [{
            "world_id": r.world_id,
            "name": r.name,
            "theme": r.theme,
            "updated_at": r.updated_at.strftime("%Y-%m-%d %H:%M:%S")
        } for r in records]
