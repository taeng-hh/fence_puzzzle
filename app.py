from random import choice

import streamlit as st

from game import check_answer, solve_puzzle
from levels import LEVELS


BOARD_STYLE = """
<style>
@import url("https://fonts.googleapis.com/css2?family=Jua&display=swap");

.stApp,
.stApp :is(h1, h2, h3, p, button),
[data-testid="stDialog"] :is(h1, h2, h3, p, button) {
    font-family: "Jua", "Malgun Gothic", sans-serif;
}
.stApp {
    background-color: #f5f9ff;
}
.stApp :is(h1, h2, h3) {
    color: #163859;
}
.game-credit {
    position: fixed;
    right: max(0.75rem, env(safe-area-inset-right));
    bottom: max(0.5rem, env(safe-area-inset-bottom));
    padding: 0.15rem 0.35rem;
    border-radius: 4px;
    background-color: #f5f9ff;
    color: #405c7b;
    font-size: 0.75rem;
    pointer-events: none;
    z-index: 2;
}
.st-key-start_screen,
.st-key-size_picker {
    min-height: calc(100svh - 8rem);
    justify-content: center;
    align-items: center;
    gap: 1.5rem;
}
.st-key-start_screen h1,
.st-key-size_picker h1 {
    text-align: center;
    font-size: clamp(2rem, 7vw, 3.5rem);
}
.st-key-start_box {
    width: min(100%, 19rem, 52svh) !important;
    margin-inline: auto;
    padding: 1rem;
    border: 1px solid #aac4e1;
    border-radius: 12px;
    background: #edf5ff;
}
.start_board {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: repeat(3, 1fr);
    aspect-ratio: 1;
    border-top: 1px solid #7796ba;
    border-left: 1px solid #7796ba;
    background: #fff;
}
.start_board span {
    display: grid;
    place-items: center;
    border-right: 1px solid #7796ba;
    border-bottom: 1px solid #7796ba;
    color: #163859;
    font-size: clamp(1rem, 5vw, 2rem);
    font-weight: 700;
}
.stApp button[kind="primary"],
.st-key-start_box button,
[data-testid="stDialog"] button[kind="primary"] {
    background: #245d9c;
    border-color: #245d9c;
    color: white;
}
.st-key-size_picker {
    max-width: 44rem;
    margin-inline: auto;
}
.st-key-size_picker [data-testid="stHorizontalBlock"],
.st-key-fence_board [data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap;
}
.st-key-size_picker [data-testid="stColumn"],
.st-key-fence_board [data-testid="stColumn"] {
    flex: 1 1 0 !important;
    min-width: 0;
}
.st-key-size_picker button {
    aspect-ratio: 1;
    padding: 0;
    border: 1px solid #aac4e1;
    border-radius: 12px;
    background: #edf5ff;
    color: #163859;
}
.st-key-size_picker button p {
    font-size: clamp(0.875rem, 3vw, 1.75rem);
    font-weight: 700;
}
.st-key-fence_board {
    width: min(80vw, 80svh, 100%) !important;
    margin-inline: auto;
    padding: 4px;
    background: #edf5ff;
    border: 1px solid #c3d7ef;
    border-radius: 12px;
}
.st-key-fence_board button,
.st-key-fence_board .clue,
.st-key-fence_board .dot,
.st-key-fence_board .answer-edge {
    width: 100%;
    min-height: 0;
    aspect-ratio: 1;
}
.st-key-fence_board button {
    padding: 0;
    border: 0;
    background: transparent;
    color: #405c7b;
}
.st-key-fence_board button[kind="primary"] {
    background: #245d9c;
    color: white;
}
.st-key-fence_board button:disabled {
    opacity: 1;
}
.st-key-fence_board .clue,
.st-key-fence_board .dot {
    display: grid;
    place-items: center;
    color: #163859;
}
.st-key-fence_board .clue {
    font-size: clamp(0.875rem, 3.5vw, 1.5rem);
    font-weight: 700;
}
.st-key-fence_board .dot {
    font-size: 0.5rem;
}
.st-key-fence_board .answer-edge {
    display: grid;
    place-items: center;
    color: #405c7b;
}
.st-key-fence_board .answer-edge.correct {
    position: relative;
}
.st-key-fence_board .answer-edge.correct::after {
    content: "";
    position: absolute;
    inset: 50% auto auto 50%;
    transform: translate(-50%, -50%);
    border-radius: 999px;
    background: #13743b;
    z-index: 1;
}
.st-key-fence_board .answer-edge.correct.horizontal::after {
    width: calc(200% + 3px);
    height: 3px;
}
.st-key-fence_board .answer-edge.correct.vertical::after {
    width: 3px;
    height: calc(200% + 3px);
}
.rules-slides {
    display: flex;
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    scroll-behavior: smooth;
}
.rules-slide {
    box-sizing: border-box;
    flex: 0 0 100%;
    min-width: 0;
    scroll-snap-align: start;
    scroll-snap-stop: always;
    text-align: center;
    padding: 0.75rem;
}
.rules-picture {
    display: grid;
    place-items: center;
    width: 6.5rem;
    aspect-ratio: 1;
    margin: 0.75rem auto 1rem;
    border: 4px dashed #93afd0;
    border-top: 5px solid #245d9c;
    background-color: #edf5ff;
    color: #163859;
    font-size: 2.5rem;
}
.rules-picture.two-edges {
    border-right: 5px solid #245d9c;
}
.rules-picture.closed-loop {
    border: 5px solid #245d9c;
    background-image:
        linear-gradient(#93afd0, #93afd0),
        linear-gradient(#93afd0, #93afd0);
    background-size: 1px 100%, 100% 1px;
    background-position: center;
    background-repeat: no-repeat;
}
.rules-navigation {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 1rem;
    margin-top: 0.75rem;
}
.rules-navigation button {
    background: #edf5ff;
    color: #163859;
    border: 1px solid #aac4e1;
    border-radius: 8px;
    min-width: 2.75rem;
    min-height: 2.75rem;
}
.rules-navigation button:disabled {
    opacity: 0.45;
}
@media (prefers-reduced-motion: reduce) {
    .rules-slides { scroll-behavior: auto; }
}
</style>
"""


def reset_board():
    st.session_state.edges = set()
    st.session_state.result = None
    st.session_state.solution = None


def change_level(level):
    _, puzzles = LEVELS[level]

    seen_by_level = st.session_state.setdefault("seen_puzzles", {})
    last_by_level = st.session_state.setdefault("last_puzzles", {})

    seen = seen_by_level.setdefault(level, set())
    all_indices = set(range(len(puzzles)))
    available = all_indices - seen

    if not available:
        seen.clear()
        available = (all_indices - {last_by_level[level]}) or all_indices

    puzzle_index = choice(sorted(available))
    seen.add(puzzle_index)
    last_by_level[level] = puzzle_index

    st.session_state.level = level
    st.session_state.puzzle_index = puzzle_index
    reset_board()


def toggle_edge(edge):
    edges = st.session_state.edges

    if edge in edges:
        edges.remove(edge)
    else:
        edges.add(edge)

    st.session_state.result = None


def enter_level(level):
    change_level(level)
    st.session_state.show_rules = True


@st.dialog("울타리 치기 게임 규칙")
def render_rules():
    st.html(
        """
        <div id="fence-rules-slides" class="rules-slides" tabindex="0"
             role="region" aria-label="울타리 치기 규칙 3장">
            <section class="rules-slide">
                <h3>선을 놓고 지우기</h3>
                <div class="rules-picture" role="img"
                     aria-label="한 칸의 위쪽 변에만 선이 놓인 그림"></div>
                <p>칸의 변을 누르면 선이 생겨요. 같은 변을 다시 누르면 지워져요.</p>
            </section>
            <section class="rules-slide">
                <h3>숫자만큼 선 놓기</h3>
                <div class="rules-picture two-edges" role="img"
                     aria-label="숫자 2가 적힌 칸의 위쪽과 오른쪽에 선이 놓인 그림">2</div>
                <p>숫자 2가 적힌 칸에는 네 변 중 두 변에 선을 놓아요.
                   빈칸에는 선 개수 제한이 없어요.</p>
            </section>
            <section class="rules-slide">
                <h3>하나의 닫힌 고리 만들기</h3>
                <div class="rules-picture closed-loop" role="img"
                     aria-label="네 칸의 바깥쪽을 한 바퀴 둘러싼 닫힌 울타리"></div>
                <p>모든 선을 하나의 닫힌 고리로 이어요. 선이 갈라지거나 교차하면 안 돼요.</p>
            </section>
        </div>
        <div id="fence-rules-navigation" class="rules-navigation">
            <button type="button" aria-label="이전 장" disabled>←</button>
            <span aria-live="polite">1 / 3</span>
            <button type="button" aria-label="다음 장">→</button>
        </div>
        <script>
            (() => {
                const slides = document.getElementById("fence-rules-slides");
                const navigation = document.getElementById("fence-rules-navigation");
                const [previous, counter, next] = navigation.children;
                const last = slides.children.length - 1;
                const current = () => Math.round(slides.scrollLeft / slides.clientWidth);

                function move(direction) {
                    slides.scrollTo({ left: (current() + direction) * slides.clientWidth });
                }

                previous.addEventListener("click", () => move(-1));
                next.addEventListener("click", () => move(1));
                slides.addEventListener("scroll", () => {
                    const page = current();
                    counter.textContent = (page + 1) + " / " + (last + 1);
                    previous.disabled = page === 0;
                    next.disabled = page === last;
                });
            })();
        </script>
        """,
        unsafe_allow_javascript=True,
    )
    if st.button("확인", type="primary"):
        st.rerun()


def show_size_picker():
    st.session_state.started = True
    st.session_state.pop("level", None)
    st.session_state.pop("puzzle_index", None)
    reset_board()


def render_start_screen():
    _, puzzles = LEVELS[0]
    cells = "".join(
        f"<span>{clue if clue is not None else ''}</span>"
        for row in puzzles[0]
        for clue in row
    )

    with st.container(key="start_screen"):
        st.title("울타리치기", anchor=False)
        with st.container(key="start_box"):
            st.html(
                f'<div class="start_board" role="img" '
                f'aria-label="3×3 울타리치기 게임판 미리보기">{cells}</div>'
            )
            st.button(
                "시작하기",
                type="primary",
                width="stretch",
                on_click=show_size_picker,
            )


def render_size_picker():
    with st.container(key="size_picker"):
        st.title("레벨을 선택하세요", anchor=False)
        for level, column in enumerate(st.columns(len(LEVELS), gap="small")):
            title, _ = LEVELS[level]
            column.button(
                title.split(" · ", 1)[0],
                key=f"size_{level}",
                width="stretch",
                on_click=enter_level,
                args=(level,),
            )


def submit_answer(puzzle):
    st.session_state.result = check_answer(puzzle, st.session_state.edges)


def reveal_answer(puzzle):
    edges = st.session_state.edges
    if check_answer(puzzle, edges)[0]:
        st.session_state.solution = frozenset(edges)
    else:
        st.session_state.solution = solve_puzzle(puzzle) or frozenset()


def render_edge(edge, solution):
    direction, row, col = edge
    selected = edge in (st.session_state.edges if solution is None else solution)

    if direction == "H":
        label = "━" if selected else "┄"
    else:
        label = "┃" if selected else "┆"

    if solution is not None:
        orientation = "horizontal" if direction == "H" else "vertical"
        if selected:
            st.html(f'<div class="answer-edge correct {orientation}" aria-label="정답 선"></div>')
        else:
            st.html(f'<div class="answer-edge">{label}</div>')
        return

    st.button(
        label,
        key=f"edge_{direction}_{row}_{col}",
        type="primary" if selected else "secondary",
        width="stretch",
        on_click=toggle_edge,
        args=(edge,),
    )


def render_board(puzzle, solution):
    size = len(puzzle)

    with st.container(key="fence_board", gap=None):
        for grid_row in range(2 * size + 1):
            row, row_offset = divmod(grid_row, 2)
            columns = st.columns(2 * size + 1, gap=None, vertical_alignment="center")

            for grid_col, column in enumerate(columns):
                col, col_offset = divmod(grid_col, 2)

                with column:
                    if row_offset and col_offset:
                        clue = puzzle[row][col]
                        text = "" if clue is None else str(clue)
                        st.html(f'<div class="clue">{text}</div>')
                    elif row_offset or col_offset:
                        direction = "V" if row_offset else "H"
                        render_edge((direction, row, col), solution)
                    else:
                        st.html('<div class="dot" aria-hidden="true">●</div>')


def main():
    st.set_page_config(page_title="울타리치기", layout="wide")
    st.html(BOARD_STYLE + '<footer class="game-credit">[게임 출처 : 데블스 플랜3]</footer>')

    if "puzzle_index" not in st.session_state:
        if st.session_state.get("started"):
            render_size_picker()
        else:
            render_start_screen()
        return

    level = st.session_state.level
    title, puzzles = LEVELS[level]
    puzzle = puzzles[st.session_state.puzzle_index]

    result = st.session_state.result
    solution = st.session_state.get("solution")

    st.button("크기 선택으로 돌아가기", on_click=show_size_picker)
    st.subheader(f"{level + 1}단계 · {title}")

    if st.session_state.pop("show_rules", False):
        render_rules()

    render_board(puzzle, solution or None)

    check_col, answer_col, reset_col, new_col = st.columns(4)

    check_col.button(
        "채점",
        type="primary",
        width="stretch",
        disabled=bool(solution),
        on_click=submit_answer,
        args=(puzzle,),
    )
    answer_col.button(
        "정답 확인",
        width="stretch",
        disabled=bool(solution),
        on_click=reveal_answer,
        args=(puzzle,),
    )
    reset_col.button(
        "다시 시작",
        width="stretch",
        on_click=reset_board,
    )
    new_col.button(
        "새 문제",
        width="stretch",
        on_click=change_level,
        args=(level,),
    )

    if solution:
        st.caption("초록색 선이 정답 경로예요.")
    elif solution is not None:
        st.error("이 문제의 정답 경로를 찾을 수 없어요.")

    if result is None:
        return

    passed, message = result
    if not passed:
        st.warning(message)
    else:
        st.success(message)
        if level + 1 < len(LEVELS):
            st.button("다음 단계", on_click=enter_level, args=(level + 1,))


if __name__ == "__main__":
    main()
