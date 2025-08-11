from fastapi import APIRouter

router = APIRouter()

@router.get("/healthz")
async def health() -> dict[str, str]:
    return {"status": "ok"}

@router.get("/readyz")
async def ready() -> dict[str, str]:
    # Extend with dependency checks (DB, cache, etc.)
    return {"status": "ready"}