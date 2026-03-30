from typing import Optional

from app.schemas.minimax import BranchEvaluation, MinimaxStep, Move

from .entities import Board, BranchRecord, MoveRecord, PlayerSymbol, WINNING_LINES


def to_board(raw_board: list[list[str]]) -> Board:
    return tuple(tuple(cell for cell in row) for row in raw_board)  # type: ignore[return-value]


def board_to_list(board: Board) -> list[list[str]]:
    return [list(row) for row in board]


def move_to_schema(move: MoveRecord) -> Move:
    return Move(row=move.row, col=move.col)


def available_moves(board: Board) -> list[MoveRecord]:
    return [
        MoveRecord(row=row_index, col=col_index)
        for row_index, row in enumerate(board)
        for col_index, cell in enumerate(row)
        if cell == ""
    ]


def apply_move(board: Board, move: MoveRecord, player: PlayerSymbol) -> Board:
    rows = [list(row) for row in board]
    rows[move.row][move.col] = player
    return tuple(tuple(row) for row in rows)  # type: ignore[return-value]


def get_winner(board: Board) -> Optional[PlayerSymbol]:
    for line in WINNING_LINES:
        first_row, first_col = line[0]
        first_value = board[first_row][first_col]
        if first_value == "":
            continue

        if all(board[row][col] == first_value for row, col in line[1:]):
            return first_value

    return None


def is_full(board: Board) -> bool:
    return all(cell != "" for row in board for cell in row)


def get_terminal_winner(board: Board) -> Optional[str]:
    winner = get_winner(board)
    if winner is not None:
        return winner
    if is_full(board):
        return "draw"
    return None


def other_player(player: PlayerSymbol) -> PlayerSymbol:
    return "O" if player == "X" else "X"


def score_terminal_state(
    winner: Optional[str],
    ai_player: PlayerSymbol,
    depth: int,
) -> int:
    if winner == ai_player:
        return 10 - depth
    if winner == "draw":
        return 0
    if winner is None:
        return 0
    return depth - 10


def make_branch_evaluation(branch: BranchRecord) -> BranchEvaluation:
    return BranchEvaluation(
        move=move_to_schema(branch.move),
        score=branch.score,
        resultingBoard=board_to_list(branch.resulting_board),
        winner=branch.winner,
        terminal=branch.terminal,
    )


def make_step(
    *,
    depth: int,
    player: PlayerSymbol,
    maximizing: bool,
    board: Board,
    moves: list[MoveRecord],
    evaluations: list[BranchRecord],
    chosen_move: Optional[MoveRecord],
    best_score: int,
    terminal: bool,
    winner: Optional[str],
) -> MinimaxStep:
    return MinimaxStep(
        depth=depth,
        player=player,
        maximizing=maximizing,
        board=board_to_list(board),
        availableMoves=[move_to_schema(move) for move in moves],
        evaluations=[make_branch_evaluation(branch) for branch in evaluations],
        chosenMove=move_to_schema(chosen_move) if chosen_move is not None else None,
        bestScore=best_score,
        terminal=terminal,
        winner=winner,
    )
