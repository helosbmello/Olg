from fastapi import APIRouter

from app.domain.minimax.services import solve_minimax
from app.schemas.minimax import MinimaxRequest, MinimaxResponse


router = APIRouter(prefix="/minimax", tags=["Minimax"])


@router.post("", response_model=MinimaxResponse)
async def run_minimax(payload: MinimaxRequest) -> MinimaxResponse:
    """Calcula a melhor jogada do jogo da velha usando o algoritmo Minimax."""
    return solve_minimax(payload)
