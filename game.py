from collections import defaultdict
from itertools import combinations


def cell_edges(row, col):
    """한 칸의 위, 아래, 왼쪽, 오른쪽 변을 반환합니다."""
    return (
        ("H", row, col),
        ("H", row + 1, col),
        ("V", row, col),
        ("V", row, col + 1),
    )


def is_single_loop(edges):
    if not edges:
        return False

    neighbors = defaultdict(set)

    for direction, row, col in edges:
        start = (row, col)
        end = (row, col + 1) if direction == "H" else (row + 1, col)

        neighbors[start].add(end)
        neighbors[end].add(start)

    # 사용한 점마다 선이 정확히 두 개 연결되어야 합니다.
    # 선이 끊기거나 갈라지거나 교차하는 점을 여기서 걸러냅니다.
    if any(len(adjacent) != 2 for adjacent in neighbors.values()):
        return False

    # 한 점에서 출발해 연결된 점을 모두 방문합니다.
    start = next(iter(neighbors))
    visited = {start}
    pending = [start]

    while pending:
        point = pending.pop()
        for neighbor in neighbors[point] - visited:
            visited.add(neighbor)
            pending.append(neighbor)

    # 고리가 여러 개라면 한 점에서 전체를 방문할 수 없습니다.
    return len(visited) == len(neighbors)


def check_answer(puzzle, edges):
    if not edges:
        return False, "울타리를 먼저 놓아 주세요."

    for row, clue_row in enumerate(puzzle):
        for col, clue in enumerate(clue_row):
            if clue is None:
                continue

            count = sum(edge in edges for edge in cell_edges(row, col))

            if count != clue:
                return False, (
                    f"{row + 1}행 {col + 1}열에는 울타리 {clue}개가 필요합니다. "
                    f"현재 {count}개입니다."
                )

    if not is_single_loop(edges):
        return False, "모든 울타리를 하나의 닫힌 고리로 연결하세요."

    return True, "정답입니다! 모든 숫자 단서를 만족하는 고리를 완성했어요."


def solve_puzzle(puzzle):
    """숫자 단서와 꼭짓점 조건을 만족하는 닫힌 고리 하나를 찾습니다."""
    vertices = defaultdict(list)
    constraints = []
    all_edges = set()

    def add_constraint(edges, counts):
        edges = frozenset(edges)
        patterns = tuple(frozenset(group) for count in counts
                         for group in combinations(sorted(edges), count))
        constraints.append((edges, patterns))

    for row, clue_row in enumerate(puzzle):
        for col, clue in enumerate(clue_row):
            edges = cell_edges(row, col)
            all_edges.update(edges)
            if clue is not None:
                add_constraint(edges, (clue,))

    for edge in sorted(all_edges):
        direction, row, col = edge
        end = (row, col + 1) if direction == "H" else (row + 1, col)
        vertices[row, col].append(edge)
        vertices[end].append(edge)
    for edges in vertices.values():
        add_constraint(edges, (0, 2))

    def search(included, excluded):
        while True:
            size = len(included) + len(excluded)
            branch = None
            for edges, patterns in constraints:
                required = edges & included
                forbidden = edges & excluded
                options = [pattern for pattern in patterns
                           if required <= pattern and not pattern & forbidden]
                if not options:
                    return None
                included.update(frozenset.intersection(*options))
                excluded.update(edges - frozenset.union(*options))
                if len(options) > 1 and (branch is None or len(options) < len(branch[1])):
                    branch = edges, options
            if size == len(included) + len(excluded):
                break

        if branch is None:
            return frozenset(included) if is_single_loop(included) else None

        edges, options = branch
        for option in options:
            solution = search(included | option, excluded | (edges - option))
            if solution is not None:
                return solution
        return None

    return search(set(), set())
