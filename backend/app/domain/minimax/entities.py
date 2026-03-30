from dataclasses import dataclass
from typing import Literal, Optional


PlayerSymbol = Literal["X", "O"]
CellValue = Literal["X", "O", ""]
Board = tuple[tuple[CellValue, CellValue, CellValue], tuple[CellValue, CellValue, CellValue], tuple[CellValue, CellValue, CellValue]]


WINNING_LINES = (
    ((0, 0), (0, 1), (0, 2)),
    ((1, 0), (1, 1), (1, 2)),
    ((2, 0), (2, 1), (2, 2)),
    ((0, 0), (1, 0), (2, 0)),
    ((0, 1), (1, 1), (2, 1)),
    ((0, 2), (1, 2), (2, 2)),
    ((0, 0), (1, 1), (2, 2)),
    ((0, 2), (1, 1), (2, 0)),
)


@dataclass(frozen=True)
class MoveRecord:
    row: int
    col: int


@dataclass(frozen=True)
class BranchRecord:
    move: MoveRecord
    score: int
    resulting_board: Board
    winner: Optional[Literal["X", "O", "draw"]]
    terminal: bool


@dataclass(frozen=True)
class MinimaxResult:
    score: int
    best_move: Optional[MoveRecord]
    winner: Optional[Literal["X", "O", "draw"]]
    terminal: bool
