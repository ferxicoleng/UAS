
import pytest

from dfs import dfs
from puzzle import (
    GOAL_STATE,
    get_neighbors
)


ORDER_A = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

ORDER_B = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0)
]


TEST_CASES = [
    ("Goal State", GOAL_STATE),
    ("Satu Langkah", (1, 2, 3, 4, 5, 6, 7, 0, 8)),
    ("Dua Langkah", (1, 2, 3, 4, 0, 6, 7, 5, 8)),
    ("Konfigurasi Menantang", (1, 3, 6, 5, 0, 2, 4, 7, 8))
]


def validate_path(path, initial_state, goal_state):
    if path is None or len(path) == 0:
        return False

    # Pastikan titik awal dan akhir benar
    if path[0] != initial_state:
        return False

    if path[-1] != goal_state:
        return False

    # Pastikan tidak ada state yang berulang
    if len(path) != len(set(path)):
        return False

    # Pastikan setiap perpindahan legal
    for i in range(len(path) - 1):
        current_state = path[i]
        next_state = path[i + 1]

        legal_neighbors = get_neighbors(current_state)

        if next_state not in legal_neighbors:
            return False

    return True


@pytest.mark.parametrize(
    "scenario, initial_state",
    TEST_CASES
)
@pytest.mark.parametrize(
    "order_name, directions",
    [
        ("Urutan A", ORDER_A),
        ("Urutan B", ORDER_B)
    ]
)
def test_solution_path(scenario, initial_state, order_name, directions):
    path, discovered, expanded, max_stack = dfs(
        initial_state,
        directions=directions
    )

    assert path is not None, (
        f"{scenario} - {order_name}: solusi tidak ditemukan"
    )

    assert validate_path(
        path,
        initial_state,
        GOAL_STATE
    ), f"{scenario} - {order_name}: jalur tidak valid"


ONE_STEP_STATE = (
    1, 2, 3,
    4, 5, 6,
    7, 0, 8
)

TWO_STEP_STATE = (
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
)


@pytest.mark.parametrize(
    "path, initial_state",
    [
        (None, ONE_STEP_STATE),
        ([], ONE_STEP_STATE),
        ([GOAL_STATE], ONE_STEP_STATE),
        ([ONE_STEP_STATE], ONE_STEP_STATE),
        ([TWO_STEP_STATE, GOAL_STATE], TWO_STEP_STATE),
        (
            [
                ONE_STEP_STATE,
                GOAL_STATE,
                ONE_STEP_STATE,
                GOAL_STATE
            ],
            ONE_STEP_STATE
        )
    ],
    ids=[
        "path-none",
        "path-empty",
        "wrong-start",
        "wrong-end",
        "illegal-move",
        "repeated-state"
    ]
)
def test_validate_path_rejects_invalid_paths(path, initial_state):
    assert not validate_path(
        path,
        initial_state,
        GOAL_STATE
    )


def test_unsolvable_puzzle():
    initial_state = (
        1, 2, 3,
        4, 5, 6,
        8, 7, 0
    )

    path, discovered, expanded, max_stack = dfs(initial_state)

    assert path is None
