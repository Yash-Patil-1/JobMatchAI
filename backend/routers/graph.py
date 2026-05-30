"""
Skills Knowledge Graph endpoints.
"""

from fastapi import APIRouter, HTTPException
from services.graph_service import GraphService

router = APIRouter()
graph_service = GraphService()


@router.get("/skills")
async def get_skills_graph():
    """Get the full skills knowledge graph for visualization."""
    return graph_service.get_graph_data()


@router.get("/skills/{skill}")
async def get_skill_info(skill: str):
    """Get info and related skills for a specific skill."""
    info = graph_service.get_skill_info(skill)
    if not info:
        raise HTTPException(status_code=404, detail=f"Skill '{skill}' not found in graph.")
    return info
