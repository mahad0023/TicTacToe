import streamlit as st

from game.board import Board
from game.ai import random_move, best_move

PVP = "Player vs Player"
PVC = "Player vs Computer"
HUMAN, COMPUTER = "X", "O"

st.set_page_config(page_title="Tic Tac Toe", page_icon="🎮", layout="centered")

# Make the board buttons big
st.markdown(
    """
    <style>
    div.stButton > button {
        height: 5rem;
        font-size: 2.2rem;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- state helpers ----------
def new_game():
    s = st.session_state
    s.board = Board()
    s.current = "X"
    s.game_over = False
    s.winner = None
    s.win_line = ()


def reset_scores():
    st.session_state.scores = {"X": 0, "O": 0, "Draw": 0}


def reset_everything():
    reset_scores()
    new_game()


def init_state():
    if "board" not in st.session_state:
        st.session_state.mode = PVC
        st.session_state.difficulty = "Hard"
        reset_scores()
        new_game()


def make_move(position):
    s = st.session_state
    symbol = s.current
    s.board.place(position, symbol)

    line = s.board.winning_line()
    if line:
        s.game_over = True
        s.winner = symbol
        s.win_line = line
        s.scores[symbol] += 1
    elif s.board.is_full():
        s.game_over = True
        s.scores["Draw"] += 1
    else:
        s.current = "O" if symbol == "X" else "X"


def handle_click(position):
    s = st.session_state
    if s.game_over or not s.board.is_valid_move(position):
        return

    make_move(position)

    # Computer replies right away in single-player mode
    if s.mode == PVC and not s.game_over:
        if s.difficulty == "Hard":
            move = best_move(s.board, COMPUTER, HUMAN)
        else:
            move = random_move(s.board)
        make_move(move)


init_state()
s = st.session_state

# ---------- sidebar ----------
with st.sidebar:
    st.header("Settings")
    st.radio("Game mode", [PVC, PVP], key="mode", on_change=reset_everything)
    if s.mode == PVC:
        st.radio("Difficulty", ["Easy", "Hard"], key="difficulty",
                 on_change=new_game)
        st.caption("Hard uses minimax and cannot be beaten.")
    st.button("New game", on_click=new_game, use_container_width=True)
    st.button("Reset scores", on_click=reset_scores, use_container_width=True)

# ---------- header and scoreboard ----------
st.title("🎮 Tic Tac Toe")

name_x = "You (X)" if s.mode == PVC else "Player X"
name_o = "Computer (O)" if s.mode == PVC else "Player O"

c1, c2, c3 = st.columns(3)
c1.metric(name_x, s.scores["X"])
c2.metric("Draws", s.scores["Draw"])
c3.metric(name_o, s.scores["O"])

# ---------- status message ----------
if s.game_over:
    if s.winner:
        who = name_x if s.winner == "X" else name_o
        st.success(f"🏆 {who} wins!")
    else:
        st.warning("🤝 It's a draw!")
else:
    who = name_x if s.current == "X" else name_o
    st.info(f"Turn: {who}")

# ---------- board ----------
NBSP = "\u00a0"  # keeps empty buttons from collapsing
for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        i = row * 3 + col
        cell = s.board.cells[i]
        cols[col].button(
            cell if cell != " " else NBSP,
            key=f"cell_{i}",
            on_click=handle_click,
            args=(i,),
            disabled=(cell != " " or s.game_over),
            type="primary" if i in s.win_line else "secondary",
            use_container_width=True,
        )

if s.game_over:
    st.button("▶ Play again", on_click=new_game, type="primary")
    