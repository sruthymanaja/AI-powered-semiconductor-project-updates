from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Welcome to Project AI Agent"
    }


@router.get("/health")
def health():
    return {
        "status": "healthy"
    }