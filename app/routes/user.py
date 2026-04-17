from fastapi import APIRouter
from app.core.metrics import ACTIVE_USERS, LOGIN_COUNT

router = APIRouter()

# Simulated user store
active_users = set()

@router.post("/login/{user_id}")
def login(user_id: str):
    active_users.add(user_id)
    ACTIVE_USERS.set(len(active_users))
    LOGIN_COUNT.inc()
    return {"message": f"{user_id} logged in"}

@router.post("/logout/{user_id}")
def logout(user_id: str):
    active_users.discard(user_id)
    ACTIVE_USERS.set(len(active_users))
    return {"message": f"{user_id} logged out"}