import json
import gzip
import chessmens
import pathlib


def save_game(board: chessmens.ChessBoard, name):
    dir = pathlib.Path(f"{pathlib.Path.home}/.cli_chess/{name}.json.gz")
    dir.parent.mkdir(exist_ok=True, parents=True)
    data = board.__to_list__()
    with gzip.open(dir, "wt", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    return True


def load_game(name):
    dir = pathlib.Path(f"{pathlib.Path.home}/.cli_chess/{name}.json.gz")
    with gzip.open(dir, "rt", encoding="utf-8") as f:
        data = json.load(f)
    return chessmens.ChessBoard.__from_list__(data)
