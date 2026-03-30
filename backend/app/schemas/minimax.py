from typing import Literal, Optional

from pydantic import BaseModel, Field, model_validator


PlayerSymbol = Literal["X", "O"]
CellValue = Literal["X", "O", ""]
MatchWinner = Literal["X", "O", "draw"]
MinimaxStatus = Literal["success", "finished"]


class Move(BaseModel):
    row: int = Field(ge=0, le=2)
    col: int = Field(ge=0, le=2)


class MinimaxRequest(BaseModel):
    board: list[list[CellValue]]
    currentPlayer: PlayerSymbol
    aiPlayer: PlayerSymbol

    @model_validator(mode="after")
    def validate_board(self):
        if len(self.board) != 3 or any(len(row) != 3 for row in self.board):
            raise ValueError("O tabuleiro do jogo da velha precisa ser 3x3.")

        x_count = sum(cell == "X" for row in self.board for cell in row)
        o_count = sum(cell == "O" for row in self.board for cell in row)

        if o_count > x_count or x_count - o_count > 1:
            raise ValueError("O tabuleiro informado possui uma quantidade invalida de jogadas.")

        expected_player = "X" if x_count == o_count else "O"
        if self.currentPlayer != expected_player:
            raise ValueError(
                f"currentPlayer deveria ser '{expected_player}' para o estado atual do tabuleiro."
            )

        winner = _get_winner(self.board)
        if winner is not None and any(cell == "" for row in self.board for cell in row):
            raise ValueError("A partida ja possui um vencedor; nao e possivel pedir nova jogada.")

        if winner is not None and self.currentPlayer == winner:
            raise ValueError("A partida ja terminou; nao ha proxima jogada para o vencedor.")

        return self


class BranchEvaluation(BaseModel):
    move: Move
    score: int
    resultingBoard: list[list[CellValue]]
    winner: Optional[MatchWinner]
    terminal: bool


class MinimaxStep(BaseModel):
    depth: int
    player: PlayerSymbol
    maximizing: bool
    board: list[list[CellValue]]
    availableMoves: list[Move]
    evaluations: list[BranchEvaluation]
    chosenMove: Optional[Move]
    bestScore: int
    terminal: bool
    winner: Optional[MatchWinner]


class MinimaxResponse(BaseModel):
    status: MinimaxStatus
    bestMove: Optional[Move]
    score: int
    winner: Optional[MatchWinner]
    terminal: bool
    evaluatedStates: int
    steps: list[MinimaxStep]
    message: str


def _get_winner(board: list[list[CellValue]]) -> Optional[PlayerSymbol]:
    lines = []
    lines.extend(board)
    lines.extend([[board[row][col] for row in range(3)] for col in range(3)])
    lines.append([board[i][i] for i in range(3)])
    lines.append([board[i][2 - i] for i in range(3)])

    for line in lines:
        if line[0] != "" and line.count(line[0]) == 3:
            return line[0]

    return None
