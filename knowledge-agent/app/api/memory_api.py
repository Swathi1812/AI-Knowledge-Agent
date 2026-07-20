from fastapi import APIRouter

from app.memory import (
    get_preferences,
    clear_preferences
)

router = APIRouter()


@router.get("/memory/{user_id}")
def view_memory(user_id: str):

    preferences = get_preferences(user_id)

    return {
        "user_id": user_id,
        "preferences": preferences
    }


@router.delete("/memory/{user_id}")
def delete_memory(user_id: str):

    clear_preferences(user_id)

    return {
        "message": "User memory cleared."
    }