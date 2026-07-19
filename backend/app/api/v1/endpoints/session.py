from fastapi import APIRouter, Depends 
from app.api.deps import get_current_user 
from app.models.identity.user import User 

router = APIRouter() 


@router.get("/me") 
async def current_user( current_user: User = Depends(get_current_user), ): 
    return { "id": str(current_user.id), "name": current_user.name, "email": current_user.email, "level": current_user.level, "xp": current_user.xp, "life_score": current_user.life_score, } 
    
@router.post("/reset") 
async def reset_session( current_user: User = Depends(get_current_user), ): 
    current_user.level = 1 
    current_user.xp = 0 
    current_user.life_score = 50 
    return { "message": "Demo session reset.", "user": { "name": current_user.name, "level": current_user.level, "xp": current_user.xp, "life_score": current_user.life_score, }, } 

@router.post("/boost") 
def boost_session( current_user: User = Depends(get_current_user), ): 
    current_user.level += 1 
    current_user.xp += 500 
    current_user.life_score += 2 
    return { "message": "Demo progress updated.", "user": { "level": current_user.level, "xp": current_user.xp, "life_score": current_user.life_score, }, }