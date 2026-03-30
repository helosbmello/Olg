from math import inf
from typing import Optional

from app.schemas.minimax import MinimaxRequest, MinimaxResponse

from .entities import Board, BranchRecord, MinimaxResult, MoveRecord
from .utils import (
    apply_move,
    available_moves,
    get_terminal_winner,
    make_step,
    other_player,
    score_terminal_state,
    to_board,
)


def solve_minimax(payload: MinimaxRequest) -> MinimaxResponse:
    board = to_board(payload.board)
    steps = []
    evaluated_states = 0

    def minimax(
        state: Board,
        player: str,
        depth: int,
    ) -> MinimaxResult:
        nonlocal evaluated_states
        evaluated_states += 1

        terminal_winner = get_terminal_winner(state)
        maximizing = player == payload.aiPlayer

        if terminal_winner is not None:
            score = score_terminal_state(terminal_winner, payload.aiPlayer, depth)
            steps.append(
                make_step(
                    depth=depth,
                    player=player,  # type: ignore[arg-type]
                    maximizing=maximizing,
                    board=state,
                    moves=[],
                    evaluations=[],
                    chosen_move=None,
                    best_score=score,
                    terminal=True,
                    winner=terminal_winner,
                )
            )
            return MinimaxResult(
                score=score,
                best_move=None,
                winner=terminal_winner,
                terminal=True,
            )

        moves = available_moves(state)
        evaluations: list[BranchRecord] = []
        best_move: Optional[MoveRecord] = None
        best_score = -inf if maximizing else inf

        for move in moves:
            next_state = apply_move(state, move, player)  # type: ignore[arg-type]
            result = minimax(next_state, other_player(player), depth + 1)
            evaluations.append(
                BranchRecord(
                    move=move,
                    score=result.score,
                    resulting_board=next_state,
                    winner=result.winner,
                    terminal=result.terminal,
                )
            )

            if maximizing:
                if result.score > best_score:
                    best_score = result.score
                    best_move = move
            elif result.score < best_score:
                best_score = result.score
                best_move = move

        winner = get_terminal_winner(state)
        steps.append(
            make_step(
                depth=depth,
                player=player,  # type: ignore[arg-type]
                maximizing=maximizing,
                board=state,
                moves=moves,
                evaluations=evaluations,
                chosen_move=best_move,
                best_score=int(best_score),
                terminal=winner is not None,
                winner=winner,
            )
        )

        return MinimaxResult(
            score=int(best_score),
            best_move=best_move,
            winner=winner,
            terminal=winner is not None,
        )

    current_winner = get_terminal_winner(board)
    if current_winner is not None:
        score = score_terminal_state(current_winner, payload.aiPlayer, 0)
        return MinimaxResponse(
            status="finished",
            bestMove=None,
            score=score,
            winner=current_winner,
            terminal=True,
            evaluatedStates=0,
            steps=[],
            message="A partida ja terminou; nao existe jogada para calcular.",
        )

    result = minimax(board, payload.currentPlayer, 0)
    steps.reverse()

    return MinimaxResponse(
        status="success",
        bestMove=result.best_move and {"row": result.best_move.row, "col": result.best_move.col},
        score=result.score,
        winner=result.winner,
        terminal=result.terminal,
        evaluatedStates=evaluated_states,
        steps=steps,
        message="Melhor jogada calculada com sucesso usando Minimax.",
    )
