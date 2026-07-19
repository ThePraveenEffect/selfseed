from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/")
async def health(db: AsyncSession = Depends(get_db)):
    try:
        # Execute the query
        result = await db.execute(text("SELECT 1"))
        # Get the scalar value
        value = result.scalar()
        
        return {
            "status": "ok",
            "database": "connected",
            "test_query": value
        }
    except Exception as e:
        logger.error(f"Database health check failed: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Database connection failed: {str(e)}"
        )

@router.get("/detailed")
async def detailed_health(db: AsyncSession = Depends(get_db)):
    try:
        # Test connection
        await db.execute(text("SELECT 1"))
        
        # Get database version
        version_result = await db.execute(text("SELECT version()"))
        version = version_result.scalar()
        
        return {
            "status": "ok",
            "version": version,
            "message": "Database connection is healthy"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }