import random

# import pathlib


def load_sudoku(filename: str) -> list[list[int]] | str:
    if not filename:
        return "Файл нет!"

    with open(filename, mode="r", encoding="utf-8") as file:
        text = file.read()  # читаем файл и получаем строки

    text_without_grid = text.split(
        "Grid "
    )[
        1:
    ]  # берем grid по нему разделяем и берем все что справа от grid ('01\n003020600\n90030500)
    all_sudokus = []  # хранилище всех судоку

    for puzzle_text in (
        text_without_grid
    ):  # проходимся по судоку в виде строки с\n и отбрасываем 01 и тд
        sudoku = puzzle_text.splitlines()[1:]  # режет по \n тоже список делает
        one_sudoku = []  # 9 строк

        for line in sudoku:
            row = []
            for symbol in line:
                row.append(int(symbol))
            one_sudoku.append(row)

        all_sudokus.append(one_sudoku)  # в итоге список списков

    return all_sudokus


def random_sudoku(all_sudokus: list):
    random_index = random.randrange(len(all_sudokus))
    return all_sudokus[random_index]


puzzels = load_sudoku("sudoku.txt")
random_puzzle = random_sudoku(puzzels)

print(random_puzzle)
