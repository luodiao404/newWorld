from fastapi import FastAPI, Body, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from core.persistence import PersistenceManager
from core.logic import StoryEngine, InferenceEngine
from core.schema import InteractionResponse, GameState
from core.database import init_db, SessionLocal, User
import jwt
import datetime
from passlib.context import CryptContext

app = FastAPI()
SECRET_KEY = "your-secret-key"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
pm = PersistenceManager()
engine = StoryEngine(pm)
inference = InferenceEngine(pm)

@app.on_event("startup")
def startup(): init_db()

# --- 认证工具 ---
def get_current_user(token: str = Body(..., embed=True)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user = pm.get_user(payload["sub"])
        if not user: raise HTTPException(status_code=401)
        return user
    except: raise HTTPException(status_code=401)

# --- 路由 ---
@app.post("/auth/register")
async def register(username: str = Body(..., embed=True), password: str = Body(..., embed=True)):
    if pm.get_user(username): raise HTTPException(status_code=400, detail="User exists")
    pm.create_user(username, pwd_context.hash(password))
    return {"message": "Success"}

@app.post("/auth/login")
async def login(username: str = Body(..., embed=True), password: str = Body(..., embed=True)):
    user = pm.get_user(username)
    if not user or not pwd_context.verify(password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    token = jwt.encode({"sub": username, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24)}, SECRET_KEY)
    return {"token": token, "username": username, "active_world": user.active_world_id}

@app.post("/world/create")
async def create_world(
    token: str = Body(..., embed=True),
    name: str = Body(..., embed=True),
    theme: str = Body(..., embed=True),
    background: str = Body(..., embed=True)
):
    user = get_current_user(token)
    res = engine.create_world(name, theme, background)
    # 强制关联用户并设为当前活动世界
    pm.save_for_user(user.id, res.state)
    pm.set_active_world(user.id, res.state.world_id)
    return res

@app.post("/world/activate")
async def activate_world(token: str = Body(..., embed=True), world_id: str = Body(..., embed=True)):
    """用户从自己的多个世界中选择一个进入游玩"""
    user = get_current_user(token)
    world = pm.load_for_user(user.id, world_id)
    if not world: raise HTTPException(status_code=404, detail="World not found")
    pm.set_active_world(user.id, world_id)
    return {"message": "Activated", "world_id": world_id}

@app.post("/world/action")
async def take_action(
    token: str = Body(..., embed=True),
    action: str = Body(..., embed=True)
):
    user = get_current_user(token)
    if not user.active_world_id:
        raise HTTPException(status_code=400, detail="No active world")
    
    # 核心：只能对当前活动的世界进行推演
    res = inference.process_action(user.active_world_id, action)
    pm.save_for_user(user.id, res.state)
    return res

@app.post("/worlds")
async def list_worlds(token: str = Body(..., embed=True)):
    user = get_current_user(token)
    return pm.list_user_worlds(user.id)

app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
