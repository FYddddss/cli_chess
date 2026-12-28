class Chess:
    pass


class ChessError(Exception):
    pass


class ChessPieceError(ChessError):
    pass


class ChessPiecePositionError(ChessPieceError):
    pass


class ChessPieceColorError(ChessPieceError):
    pass


class ChessMoveError(ChessError):
    pass


class ChessMoveNeedFigureInfo(ChessMoveError):
    pass


class ChessWinError(ChessError):
    pass


# Пешка
class Pawn(Chess):
    def __init__(self, x: int, y: int, color: str, board: "ChessBoard", /):
        self.is_first = True
        if x not in range(8) or y not in range(8):
            raise ChessPiecePositionError(f"Invalid position for Pawn: X: {x}, Y: {y}")
        self.x = x
        self.y = y
        if type(color) is not str:
            raise ChessPieceColorError(
                f"Invalid color for Pawn, excepted 'white' or 'black' gived {color}"
            )
        elif color not in ["white", "black"]:
            raise ChessPieceColorError(
                f"Invalid color for Pawn, excepted 'white' or 'black' gived {color}"
            )
        else:
            self.color = color
        if type(board) is not ChessBoard:
            raise ChessPieceError(
                f"Invalid ChessBoard for Pawn, excepted ChessBoard gived {board}"
            )
        self.board = board

    def __to_list__(self):
        return [self.x, self.y, self.color, type(self), self.is_first]

    @classmethod
    def __from_list__(cls, l: list, board):
        res = cls(l[0], l[1], l[2], board)
        res.is_first = l[4]
        return res

    def __moves__(self):
        res = []
        if self.color == "black":
            if self.is_first and self.x + 2 <= 7:
                if (
                    self.board.board[self.x + 1][self.y] is None
                    and self.board.board[self.x + 2][self.y] is None
                ):
                    res.append((self.x + 2, self.y))
            if self.x + 1 <= 7 and self.board.board[self.x + 1][self.y] is None:
                res.append((self.x + 1, self.y))
            if (
                self.x + 1 <= 7
                and self.y + 1 <= 7
                and self.board.board[self.x + 1][self.y + 1] is not None
                and self.board.board[self.x + 1][self.y + 1].color != self.color
            ):
                res.append((self.x + 1, self.y + 1))
            if (
                self.x + 1 <= 7
                and self.y - 1 >= 0
                and self.board.board[self.x + 1][self.y - 1] is not None
                and self.board.board[self.x + 1][self.y - 1].color != self.color
            ):
                res.append((self.x + 1, self.y - 1))
        else:
            if self.is_first and self.x - 2 >= 0:
                if (
                    self.board.board[self.x - 1][self.y] is None
                    and self.board.board[self.x - 2][self.y] is None
                ):
                    res.append((self.x - 2, self.y))
            if self.x - 1 >= 0 and self.board.board[self.x - 1][self.y] is None:
                res.append((self.x - 1, self.y))
            if (
                self.x - 1 >= 0
                and self.y + 1 <= 7
                and self.board.board[self.x - 1][self.y + 1] is not None
                and self.board.board[self.x - 1][self.y + 1].color != self.color
            ):
                res.append((self.x - 1, self.y + 1))
            if (
                self.x - 1 >= 0
                and self.y - 1 >= 0
                and self.board.board[self.x - 1][self.y - 1] is not None
                and self.board.board[self.x - 1][self.y - 1].color != self.color
            ):
                res.append((self.x - 1, self.y - 1))
        return tuple(res)

    def __player_move__(self, x: int, y: int, what_figure=None):
        if (x, y) in self.__moves__():
            check = 7 if self.color == "black" else 0
            if check == x:
                if what_figure is None:
                    raise ChessMoveNeedFigureInfo("Need third argument")
                elif what_figure in [Bishop, Rook, Knight, Queen]:
                    self.board.board[self.x][self.y] = None
                    self.board.board[x][y] = what_figure(x, y, self.color, self.board)
                    return True
                else:
                    raise ChessMoveNeedFigureInfo("Figure is invalid")
            self.board.board[self.x][self.y] = None
            self.x = x
            self.y = y
            self.board.board[x][y] = self
            self.is_first = False
            return True
        else:
            return False

    def __str__(self):
        return "P" if self.color == "white" else "p"


# Слон
class Bishop(Chess):
    def __init__(self, x: int, y: int, color: str, board: "ChessBoard", /):
        if x not in range(8) or y not in range(8):
            raise ChessPiecePositionError(
                f"Invalid position for Bishop: X: {x}, Y: {y}"
            )
        self.x = x
        self.y = y

        if type(color) is not str:
            raise ChessPieceColorError(
                f"Invalid color for Bishop, expected 'white' or 'black', given {color!r}"
            )
        if color not in ("white", "black"):
            raise ChessPieceColorError(
                f"Invalid color for Bishop, expected 'white' or 'black', given {color!r}"
            )
        self.color = color

        if type(board) is not ChessBoard:
            raise ChessPieceError(
                f"Invalid ChessBoard for Bishop, expected ChessBoard, given {board!r}"
            )
        self.board = board

    def __to_list__(self):
        return [self.x, self.y, self.color, type(self)]

    @classmethod
    def __from_list__(cls, l: list, board):
        return cls(l[0], l[1], l[2], board)

    def __str__(self):
        return "B" if self.color == "white" else "b"

    def __moves__(self):
        res = []
        x = True
        y = True
        x_rev = True
        y_rev = True
        for check in range(1, 8):
            if x:
                if (
                    self.x + check <= 7
                    and self.y + check <= 7
                    and self.board.board[self.x + check][self.y + check] is None
                ):
                    res.append((self.x + check, self.y + check))
                elif (
                    self.x + check <= 7
                    and self.y + check <= 7
                    and self.board.board[self.x + check][self.y + check].color
                    != self.color
                ):
                    res.append((self.x + check, self.y + check))
                    x = False
                else:
                    x = False
            if x_rev:
                if (
                    self.x - check >= 0
                    and self.y - check >= 0
                    and self.board.board[self.x - check][self.y - check] is None
                ):
                    res.append((self.x - check, self.y - check))
                elif (
                    self.x - check >= 0
                    and self.y - check >= 0
                    and self.board.board[self.x - check][self.y - check].color
                    != self.color
                ):
                    res.append((self.x - check, self.y - check))
                    x_rev = False
                else:
                    x_rev = False
            if y:
                if (
                    self.x + check <= 7
                    and self.y - check >= 0
                    and self.board.board[self.x + check][self.y - check] is None
                ):
                    res.append((self.x + check, self.y - check))
                elif (
                    self.x + check <= 7
                    and self.y - check >= 0
                    and self.board.board[self.x + check][self.y - check].color
                    != self.color
                ):
                    res.append((self.x + check, self.y - check))
                    y = False
                else:
                    y = False
            if y_rev:
                if (
                    self.x - check >= 0
                    and self.y + check <= 7
                    and self.board.board[self.x - check][self.y + check] is None
                ):
                    res.append((self.x - check, self.y + check))
                elif (
                    self.x - check >= 0
                    and self.y + check <= 7
                    and self.board.board[self.x - check][self.y + check].color
                    != self.color
                ):
                    res.append((self.x - check, self.y + check))
                    y_rev = False
                else:
                    y_rev = False
        return tuple(res)

    def __player_move__(self, x, y):
        if (x, y) in self.__moves__():
            self.board.board[self.x][self.y] = None
            self.x, self.y = x, y
            self.board.board[x][y] = self
            return True
        else:
            return False


# Ладья
class Rook(Chess):
    def __init__(self, x: int, y: int, color: str, board: "ChessBoard", /):
        if x not in range(8) or y not in range(8):
            raise ChessPiecePositionError(f"Invalid position for Rook: X: {x}, Y: {y}")
        self.x = x
        self.y = y

        if type(color) is not str:
            raise ChessPieceColorError(
                f"Invalid color for Rook, expected 'white' or 'black', given {color!r}"
            )
        if color not in ("white", "black"):
            raise ChessPieceColorError(
                f"Invalid color for Rook, expected 'white' or 'black', given {color!r}"
            )
        self.color = color

        if type(board) is not ChessBoard:
            raise ChessPieceError(
                f"Invalid ChessBoard for Rook, expected ChessBoard, given {board!r}"
            )
        self.board = board

    def __to_list__(self):
        return [self.x, self.y, self.color, type(self)]

    @classmethod
    def __from_list__(cls, l: list, board):
        return cls(l[0], l[1], l[2], board)

    def __moves__(self):
        x = True
        y = True
        x_rev = True
        y_rev = True
        res = []
        for check in range(1, 8):
            if x:
                if self.x + check <= 7:
                    if self.board.board[self.x + check][self.y] is None:
                        res.append((self.x + check, self.y))
                    elif self.board.board[self.x + check][self.y].color != self.color:
                        res.append((self.x + check, self.y))
                        x = False
                    else:
                        x = False
                else:
                    x = False
            if x_rev:
                if self.x - check >= 0:
                    if self.board.board[self.x - check][self.y] is None:
                        res.append((self.x - check, self.y))
                    elif self.board.board[self.x - check][self.y].color != self.color:
                        res.append((self.x - check, self.y))
                        x_rev = False
                    else:
                        x_rev = False
                else:
                    x_rev = False
            if y:
                if self.y + check <= 7:
                    if self.board.board[self.x][self.y + check] is None:
                        res.append((self.x, self.y + check))
                    elif self.board.board[self.x][self.y + check].color != self.color:
                        res.append((self.x, self.y + check))
                        y = False
                    else:
                        y = False
                else:
                    y = False
            if y_rev:
                if self.y - check >= 0:
                    if self.board.board[self.x][self.y - check] is None:
                        res.append((self.x, self.y - check))
                    elif self.board.board[self.x][self.y - check].color != self.color:
                        res.append((self.x, self.y - check))
                        y_rev = False
                    else:
                        y_rev = False
                else:
                    y_rev = False
        return tuple(res)

    def __player_move__(self, x, y):
        if (x, y) in self.__moves__():
            self.board.board[self.x][self.y] = None
            self.x, self.y = x, y
            self.board.board[x][y] = self
            return True
        else:
            return False

    def __str__(self):
        return "R" if self.color == "white" else "r"


# Конь
class Knight(Chess):
    def __init__(self, x: int, y: int, color: str, board: "ChessBoard", /):
        if x not in range(8) or y not in range(8):
            raise ChessPiecePositionError(f"Invalid position for Rook: X: {x}, Y: {y}")
        self.x = x
        self.y = y

        if type(color) is not str:
            raise ChessPieceColorError(
                f"Invalid color for Rook, expected 'white' or 'black', given {color!r}"
            )
        if color not in ("white", "black"):
            raise ChessPieceColorError(
                f"Invalid color for Rook, expected 'white' or 'black', given {color!r}"
            )
        self.color = color

        if type(board) is not ChessBoard:
            raise ChessPieceError(
                f"Invalid ChessBoard for Rook, expected ChessBoard, given {board!r}"
            )
        self.board = board

    def __to_list__(self):
        return [self.x, self.y, self.color, type(self)]

    @classmethod
    def __from_list__(cls, l: list, board):
        return cls(l[0], l[1], l[2], board)

    def __str__(self):
        return "N" if self.color == "white" else "n"

    def __moves__(self):
        res = []
        if (
            self.x + 2 <= 7
            and self.y + 1 <= 7
            and (
                self.board.board[self.x + 2][self.y + 1] is None
                or self.board.board[self.x + 2][self.y + 1].color != self.color
            )
        ):
            res.append((self.x + 2, self.y + 1))
        if (
            self.x + 2 <= 7
            and self.y - 1 >= 0
            and (
                self.board.board[self.x + 2][self.y - 1] is None
                or self.board.board[self.x + 2][self.y - 1].color != self.color
            )
        ):
            res.append((self.x + 2, self.y - 1))
        if (
            self.x - 2 >= 0
            and self.y + 1 <= 7
            and (
                self.board.board[self.x - 2][self.y + 1] is None
                or self.board.board[self.x - 2][self.y + 1].color != self.color
            )
        ):
            res.append((self.x - 2, self.y + 1))
        if (
            self.x - 2 >= 0
            and self.y - 1 >= 0
            and (
                self.board.board[self.x - 2][self.y - 1] is None
                or self.board.board[self.x - 2][self.y - 1].color != self.color
            )
        ):
            res.append((self.x - 2, self.y - 1))
        if (
            self.x - 1 >= 0
            and self.y + 2 <= 7
            and (
                self.board.board[self.x - 1][self.y + 2] is None
                or self.board.board[self.x - 1][self.y + 2].color != self.color
            )
        ):
            res.append((self.x - 1, self.y + 2))
        if (
            self.x + 1 <= 7
            and self.y + 2 <= 7
            and (
                self.board.board[self.x + 1][self.y + 2] is None
                or self.board.board[self.x + 1][self.y + 2].color != self.color
            )
        ):
            res.append((self.x + 1, self.y + 2))
        if (
            self.x + 1 <= 7
            and self.y - 2 >= 0
            and (
                self.board.board[self.x + 1][self.y - 2] is None
                or self.board.board[self.x + 1][self.y - 2].color != self.color
            )
        ):
            res.append((self.x + 1, self.y - 2))
        if (
            self.x - 1 >= 0
            and self.y - 2 >= 0
            and (
                self.board.board[self.x - 1][self.y - 2] is None
                or self.board.board[self.x - 1][self.y - 2].color != self.color
            )
        ):
            res.append((self.x - 1, self.y - 2))
        return tuple(res)

    def __player_move__(self, x, y):
        if (x, y) in self.__moves__():
            self.board.board[self.x][self.y] = None
            self.x, self.y = x, y
            self.board.board[x][y] = self
            return True
        return False


# Ферзь
class Queen(Chess):
    def __init__(self, x: int, y: int, color: str, board: "ChessBoard", /):
        if x not in range(8) or y not in range(8):
            raise ChessPiecePositionError(f"Invalid position for Queen: X: {x}, Y: {y}")
        self.x = x
        self.y = y

        if type(color) is not str:
            raise ChessPieceColorError(
                f"Invalid color for Queen, expected 'white' or 'black', given {color!r}"
            )
        if color not in ("white", "black"):
            raise ChessPieceColorError(
                f"Invalid color for Queen, expected 'white' or 'black', given {color!r}"
            )
        self.color = color

        if type(board) is not ChessBoard:
            raise ChessPieceError(
                f"Invalid ChessBoard for Queen, expected ChessBoard, given {board!r}"
            )
        self.board = board

    def __to_list__(self):
        return [self.x, self.y, self.color, type(self)]

    @classmethod
    def __from_list__(cls, l: list, board):
        return cls(l[0], l[1], l[2], board)

    def __str__(self):
        return "Q" if self.color == "white" else "q"

    def __moves__(self):
        res = []
        x = True
        y = True
        x_rev = True
        y_rev = True
        for check in range(1, 8):
            if x:
                if (
                    self.x + check <= 7
                    and self.y + check <= 7
                    and self.board.board[self.x + check][self.y + check] is None
                ):
                    res.append((self.x + check, self.y + check))
                elif (
                    self.x + check <= 7
                    and self.y + check <= 7
                    and self.board.board[self.x + check][self.y + check].color
                    != self.color
                ):
                    res.append((self.x + check, self.y + check))
                    x = False
                else:
                    x = False
            if x_rev:
                if (
                    self.x - check >= 0
                    and self.y - check >= 0
                    and self.board.board[self.x - check][self.y - check] is None
                ):
                    res.append((self.x - check, self.y - check))
                elif (
                    self.x - check >= 0
                    and self.y - check >= 0
                    and self.board.board[self.x - check][self.y - check].color
                    != self.color
                ):
                    res.append((self.x - check, self.y - check))
                    x_rev = False
                else:
                    x_rev = False
            if y:
                if (
                    self.x + check <= 7
                    and self.y - check >= 0
                    and self.board.board[self.x + check][self.y - check] is None
                ):
                    res.append((self.x + check, self.y - check))
                elif (
                    self.x + check <= 7
                    and self.y - check >= 0
                    and self.board.board[self.x + check][self.y - check].color
                    != self.color
                ):
                    res.append((self.x + check, self.y - check))
                    y = False
                else:
                    y = False
            if y_rev:
                if (
                    self.x - check >= 0
                    and self.y + check <= 7
                    and self.board.board[self.x - check][self.y + check] is None
                ):
                    res.append((self.x - check, self.y + check))
                elif (
                    self.x - check >= 0
                    and self.y + check <= 7
                    and self.board.board[self.x - check][self.y + check].color
                    != self.color
                ):
                    res.append((self.x - check, self.y + check))
                    y_rev = False
                else:
                    y_rev = False
        x = True
        y = True
        x_rev = True
        y_rev = True
        for check in range(1, 8):
            if x:
                if self.x + check <= 7:
                    if self.board.board[self.x + check][self.y] is None:
                        res.append((self.x + check, self.y))
                    elif self.board.board[self.x + check][self.y].color != self.color:
                        res.append((self.x + check, self.y))
                        x = False
                    else:
                        x = False
                else:
                    x = False
            if x_rev:
                if self.x - check >= 0:
                    if self.board.board[self.x - check][self.y] is None:
                        res.append((self.x - check, self.y))
                    elif self.board.board[self.x - check][self.y].color != self.color:
                        res.append((self.x - check, self.y))
                        x_rev = False
                    else:
                        x_rev = False
                else:
                    x_rev = False
            if y:
                if self.y + check <= 7:
                    if self.board.board[self.x][self.y + check] is None:
                        res.append((self.x, self.y + check))
                    elif self.board.board[self.x][self.y + check].color != self.color:
                        res.append((self.x, self.y + check))
                        y = False
                    else:
                        y = False
                else:
                    y = False
            if y_rev:
                if self.y - check >= 0:
                    if self.board.board[self.x][self.y - check] is None:
                        res.append((self.x, self.y - check))
                    elif self.board.board[self.x][self.y - check].color != self.color:
                        res.append((self.x, self.y - check))
                        y_rev = False
                    else:
                        y_rev = False
                else:
                    y_rev = False
        return tuple(res)

    def __player_move__(self, x, y):
        if (x, y) in self.__moves__():
            self.board.board[self.x][self.y] = None
            self.x, self.y = x, y
            self.board.board[x][y] = self
            return True
        else:
            return False


# Король
class King(Chess):
    def __init__(self, x: int, y: int, color: str, board: "ChessBoard", /):
        if x not in range(8) or y not in range(8):
            raise ChessPiecePositionError(f"Invalid position for King: X: {x}, Y: {y}")
        self.x = x
        self.y = y

        if type(color) is not str:
            raise ChessPieceColorError(
                f"Invalid color for King, expected 'white' or 'black', given {color!r}"
            )
        if color not in ("white", "black"):
            raise ChessPieceColorError(
                f"Invalid color for King, expected 'white' or 'black', given {color!r}"
            )
        self.color = color

        if type(board) is not ChessBoard:
            raise ChessPieceError(
                f"Invalid ChessBoard for King, expected ChessBoard, given {board!r}"
            )
        self.board = board

    def __to_list__(self):
        return [self.x, self.y, self.color, type(self)]

    @classmethod
    def __from_list__(cls, l: list, board):
        return cls(l[0], l[1], l[2], board)

    def __moves__(self):
        res = []
        if self.x + 1 <= 7 and self.board.board[self.x + 1][self.y] is None:
            res.append((self.x + 1, self.y))
        elif (
            self.x + 1 <= 7 and self.board.board[self.x + 1][self.y].color != self.color
        ):
            res.append((self.x + 1, self.y))
        if self.x - 1 >= 0 and self.board.board[self.x - 1][self.y] is None:
            res.append((self.x - 1, self.y))
        elif (
            self.x - 1 >= 0 and self.board.board[self.x - 1][self.y].color != self.color
        ):
            res.append((self.x - 1, self.y))
        if self.y + 1 <= 7 and self.board.board[self.x][self.y + 1] is None:
            res.append((self.x, self.y + 1))
        elif (
            self.y + 1 <= 7 and self.board.board[self.x][self.y + 1].color != self.color
        ):
            res.append((self.x, self.y + 1))
        if self.y - 1 >= 0 and self.board.board[self.x][self.y - 1] is None:
            res.append((self.x, self.y - 1))
        elif (
            self.y - 1 >= 0 and self.board.board[self.x][self.y - 1].color != self.color
        ):
            res.append((self.x, self.y - 1))
        if (
            self.x + 1 <= 7
            and self.y + 1 <= 7
            and self.board.board[self.x + 1][self.y + 1] is None
        ):
            res.append((self.x + 1, self.y + 1))
        elif (
            self.x + 1 <= 7
            and self.y + 1 <= 7
            and self.board.board[self.x + 1][self.y + 1].color != self.color
        ):
            res.append((self.x + 1, self.y + 1))
        if (
            self.x + 1 <= 7
            and self.y - 1 >= 0
            and self.board.board[self.x + 1][self.y - 1] is None
        ):
            res.append((self.x + 1, self.y - 1))
        elif (
            self.x + 1 <= 7
            and self.y - 1 >= 0
            and self.board.board[self.x + 1][self.y - 1].color != self.color
        ):
            res.append((self.x + 1, self.y - 1))
        if (
            self.x - 1 >= 0
            and self.y + 1 <= 7
            and self.board.board[self.x - 1][self.y + 1] is None
        ):
            res.append((self.x - 1, self.y + 1))
        elif (
            self.x - 1 >= 0
            and self.y + 1 <= 7
            and self.board.board[self.x - 1][self.y + 1].color != self.color
        ):
            res.append((self.x - 1, self.y + 1))
        if (
            self.x - 1 >= 0
            and self.y - 1 >= 0
            and self.board.board[self.x - 1][self.y - 1] is None
        ):
            res.append((self.x - 1, self.y - 1))
        elif (
            self.x - 1 >= 0
            and self.y - 1 >= 0
            and self.board.board[self.x - 1][self.y - 1].color != self.color
        ):
            res.append((self.x - 1, self.y - 1))
        return tuple(res)

    def __player_move__(self, x, y):
        tmp_move = self.board.all_moves()["black" if self.color == "white" else "white"]
        if (x, y) in tmp_move:
            return False
        tmp = self.__moves__()
        if (x, y) in tmp:
            self.board.board[self.x][self.y] = None
            self.x = x
            self.y = y
            self.board.board[x][y] = self
            return True
        return False

    def __str__(self):
        return "K" if self.color == "white" else "k"


class ChessBoard(Chess):

    def __init__(self, board=None):
        DEFAULT_CHESS_BOARD = [
            [
                Rook(0, 0, "black", self),
                Knight(0, 1, "black", self),
                Bishop(0, 2, "black", self),
                Queen(0, 3, "black", self),
                King(0, 4, "black", self),
                Bishop(0, 5, "black", self),
                Knight(0, 6, "black", self),
                Rook(0, 7, "black", self),
            ],
            [
                Pawn(1, 0, "black", self),
                Pawn(1, 1, "black", self),
                Pawn(1, 2, "black", self),
                Pawn(1, 3, "black", self),
                Pawn(1, 4, "black", self),
                Pawn(1, 5, "black", self),
                Pawn(1, 6, "black", self),
                Pawn(1, 7, "black", self),
            ],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None],
            [
                Pawn(6, 0, "white", self),
                Pawn(6, 1, "white", self),
                Pawn(6, 2, "white", self),
                Pawn(6, 3, "white", self),
                Pawn(6, 4, "white", self),
                Pawn(6, 5, "white", self),
                Pawn(6, 6, "white", self),
                Pawn(6, 7, "white", self),
            ],
            [
                Rook(7, 0, "white", self),
                Knight(7, 1, "white", self),
                Bishop(7, 2, "white", self),
                Queen(7, 3, "white", self),
                King(7, 4, "white", self),
                Bishop(7, 5, "white", self),
                Knight(7, 6, "white", self),
                Rook(7, 7, "white", self),
            ],
        ]
        self.board = DEFAULT_CHESS_BOARD if board is None else board

    def __to_list__(self):
        return [
            [piece.__to_list__() if piece is not None else None for piece in row]
            for row in self.board
        ]

    @classmethod
    def __from_list__(cls, data):
        board_obj = cls.__new__(cls)
        board_obj.board = []

        matrix = []
        for row in data:
            new_row = []
            for item in row:
                if item is None:
                    new_row.append(None)
                else:
                    piece_cls = item[3]
                    new_row.append(piece_cls.__from_list__(item, board_obj))
            matrix.append(new_row)

        board_obj.board = matrix
        return board_obj

    def __str__(self):
        res = ""
        for row in self.board:
            for cell in row:
                res += f"{cell if cell is not None else "."} "
            res += "\n"
        return res

    def all_moves(self):
        white = []
        black = []
        for row in self.board:
            for cell in row:
                if cell is not None:
                    if cell.color == "white":
                        white.extend(cell.__moves__())
                    elif cell.color == "black":
                        black.extend(cell.__moves__())
        return {"white": tuple(white), "black": tuple(black)}

    def all_moves_info(self):
        white = {}
        black = {}
        for row in self.board:
            for cell in row:
                if cell is not None:
                    if cell.color == "white":
                        white[cell] = cell.__moves__()
                    else:
                        black[cell] = cell.__moves__()
        return {"white": white, "black": black}

    def find_king(self):
        white = None
        black = None
        for row in self.board:
            for cell in row:
                if cell is not None:
                    if type(cell) is King:
                        if cell.color == "white":
                            white = (cell.x, cell.y)
                        elif cell.color == "black":
                            black = (cell.x, cell.y)

        return {"white": white, "black": black}

    def checkmait(self):
        a = self.all_moves_info()
        kings = self.find_king()
        dungers = []
        for i in a["black"]:
            if kings["white"] in a["black"][i]:
                dungers.append(i)
