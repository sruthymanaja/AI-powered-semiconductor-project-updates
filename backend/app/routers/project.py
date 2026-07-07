import asyncio
from concurrent.futures import ThreadPoolExecutor
from fastapi import APIRouter
from app.services.langchain_agent import LangChainAgentService
from app.schemas.project import ProjectRequest, ProjectResponse
from app.schemas.response import APIResponse
from app.utils.logger import logger

router = APIRouter()

agent = LangChainAgentService()
executor = ThreadPoolExecutor(max_workers=5)


PROJECT_NAMES = [
    "Tyntal national institute expansion",
    "imec malaga",
]


def _fetch_project(idx, name):
    try:
        result = agent.analyze_project(name)
        timeline = result.get("timeline", [])
        if isinstance(timeline, list):
            timeline = ", ".join(timeline[:2]) if timeline else "N/A"
        epc = result.get("epc", [])
        if isinstance(epc, list):
            epc = ", ".join(epc) if epc else "N/A"
        return {
            "id": idx,
            "project_name": name,
            "current_status": result.get("current_status", "Unknown"),
            "timeline": timeline,
            "epc_contractor": epc,
            "last_updated": result.get("key_updates", ["N/A"])[0] if result.get("key_updates") else "N/A",
        }
    except Exception as e:
        logger.error(f"Failed to fetch AI data for {name}: {e}")
        return {
            "id": idx,
            "project_name": name,
            "current_status": "Error fetching data",
            "timeline": "N/A",
            "epc_contractor": "N/A",
            "last_updated": "N/A",
        }


@router.get("/projects/latest")
async def get_latest_projects():
    logger.info("Fetching latest project statuses from AI (parallel)")
    loop = asyncio.get_event_loop()
    tasks = [loop.run_in_executor(executor, _fetch_project, idx, name) for idx, name in enumerate(PROJECT_NAMES, start=1)]
    projects = await asyncio.gather(*tasks)
    return {"success": True, "data": list(projects)}


@router.post("/project/analyze", response_model=APIResponse)
def analyze_project(request: ProjectRequest):

    logger.info(f"Received request for: {request.project_name}")

    result = agent.analyze_project(request.project_name)

    return APIResponse(
        success=True,
        message="Project analyzed successfully",
        data=result
    )