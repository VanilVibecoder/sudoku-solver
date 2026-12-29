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


def random_sudoku(all_sudokus: list) -> list[list] | str:
    if not all_sudokus:
        return "Коллекция пуста!"
    random_index = random.randrange(len(all_sudokus))
    return all_sudokus[random_index]


def check_field(one_sudoku: list) -> bool:

    if len(one_sudoku) != 9:
        return False

    for line in one_sudoku:
        if len(line) != 9:
            return False

    return True


def validation_types(one_sudoku: list) -> bool:
    if not one_sudoku:
        return False

    for line in one_sudoku:
        is_all_int = all(type(integer) is int for integer in line)

        if not is_all_int:
            return False

    return True


def validation_range(one_sudoku: list) -> bool:
    if not one_sudoku:
        return False

    for line in one_sudoku:
        is_valid = all(0 <= x <= 9 for x in line)

        if not is_valid:
            return False

    return True


def check_not_null(one_sudoku: list) -> bool:

    for line in one_sudoku:
        if sum(line) > 0:
            return True

    return False


def check_norep_line(one_sudoku: list) -> bool:
    for line in one_sudoku:
        no_zeros = [x for x in line if x != 0]
        if len(no_zeros) != len(set(no_zeros)):
            return False

    return True


def check_norep_col(one_sudoku: list) -> bool:

    for col in zip(
        *one_sudoku
    ):  # * - убирает квадаратные скобки, а zip берёт 1-й элемент из 1-й строки, 1-й из 2-й, 1-й из 3-й и кладёт их вместе в кортеж col
        no_zeros = [x for x in col if x != 0]
        if len(no_zeros) != len(set(no_zeros)):
            return False

    return True


def check_rect(one_sudoku: list) -> bool:
    blocks_left = []
    blocks_mid = []
    blocks_right = []

    for line in one_sudoku:
        top_row = line[0:3]  # левый столб
        mid_row = line[3:6]  # средний столб
        bottom_row = line[6:9]  # правый столб

        blocks_left.append(top_row)
        blocks_mid.append(mid_row)
        blocks_right.append(bottom_row)

    box = []
    for i in range(0, 7, 3):
        box.append(blocks_left[i : i + 3])
        box.append(blocks_mid[i : i + 3])
        box.append(blocks_right[i : i + 3])

    full_box = []

    for b in box:
        numbers = []
        for i in b:
            numbers.extend(i)
        full_box.append(numbers)

    for box in full_box:
        digits = [x for x in box if x != 0]

    is_valid = len(digits) == len(set(digits))
    if is_valid:  # noqa: SIM103
        return True

    return False


puzzles = load_sudoku("sudoku.txt")
random_puzzle = random_sudoku(puzzles)  # type: ignore
checking = check_field(random_puzzle)  # type: ignore
check_block_9 = check_rect(random_puzzle)
print(check_block_9)
