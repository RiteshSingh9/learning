from typing import Annotated

from fastapi import APIRouter, Depends

from tasks.core.config import Settings, get_settings

router = APIRouter(tags=["ops"])


@router.get("/health")
async def health_check(
    settings: Annotated[Settings, Depends(get_settings)],
) -> dict[str, str]:

    return {
        "status": "ok",
        "service": settings.app_name,
        "env": settings.app_env,
    }
