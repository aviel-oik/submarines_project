

def create_matrix(size: int, fill: int = 0) -> list[list[int]]:
    lst = []
    for i in range(size):
        lst.append([])
        for j in range(size):
            lst[i].append(fill)
    return lst

def create_bool_matrix(size: int, fill: bool = False) -> list[list[bool]]:
    lst = []
    for i in range(size):
        lst.append([])
        for j in range(size):
            lst[i].append(fill)
    return lst

def in_bounds(size: int, x: int, y: int) -> bool:
    return 0 <= x < size and 0 <= y < size

def count_remaining_ships(ships: list[list[int]], shots: list[list[bool]]) -> int:
    size = len(ships)
    count = 0
    for i in range(size):
        for j in range(size):
            if shots[i][j] == False and ships[i][j] == 1:
                count += 1
    return count

def render_public(ships: list[list[int]], shots: list[list[bool]]) -> str:
    size = len(ships)
    game = ""
    for i in range(size):
        for j in range(size):
            if shots[i][j] == False:
                game += "O"
            if shots[i][j] == True and ships[i][j] == 0:
                game += "X"
            if shots[i][j] == True and ships[i][j] == 1:
                game += "V"
    return game

def render_reveal(ships: list[list[int]], shots: list[list[bool]]) -> str:
    size = len(ships)
    game = ""
    for i in range(size):
        for j in range(size):
            if ships[i][j] == 1:
                game += "1"
            if ships[i][j] == 0:
                game += "0"
    return game





