# =============================================
# DBCopilot Inventory Router
# API endpoints for inventory queries
# =============================================

from fastapi import APIRouter, HTTPException
from services.db_service import (
    get_inventory_summary,
    get_all_servers,
    get_servers_by_tier,
    get_servers_by_type,
    get_last_discovery
)

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


@router.get("/summary")
def inventory_summary():
    """Get count of all databases by type"""
    try:
        data = get_inventory_summary()
        return {
            "status":  "success",
            "data":    data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/servers")
def all_servers():
    """Get full list of all discovered servers"""
    try:
        data = get_all_servers()
        return {
            "status":       "success",
            "total_servers": len(data),
            "data":          data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/servers/tier/{tier}")
def servers_by_tier(tier: int):
    """Get servers by tier number (1, 2, or 3)"""
    if tier not in [1, 2, 3]:
        raise HTTPException(
            status_code=400,
            detail="Tier must be 1, 2, or 3"
        )
    try:
        data = get_servers_by_tier(tier)
        return {
            "status": "success",
            "tier":   tier,
            "count":  len(data),
            "data":   data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/servers/type/{db_type}")
def servers_by_type(db_type: str):
    """Get servers by database type (postgres or mariadb)"""
    if db_type not in ["postgres", "mariadb", "mysql"]:
        raise HTTPException(
            status_code=400,
            detail="db_type must be postgres, mariadb, or mysql"
        )
    try:
        data = get_servers_by_type(db_type)
        return {
            "status":  "success",
            "db_type": db_type,
            "count":   len(data),
            "data":    data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/last-discovery")
def last_discovery():
    """Get timestamp of last discovery run"""
    try:
        data = get_last_discovery()
        return {
            "status": "success",
            "data":   data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
		
