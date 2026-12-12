"""Sorting & Queens Lab - an interactive Gradio app for sorting and backtracking."""
import gradio as gr

from algorithms import SORTS, DATA_TYPES, COMPLEXITY, make_data, run_sort, solve_n_queens


# ------------------------------------------------------------- HTML drawing
def bars_html(frame):
    """Draw a list as coloured bars. Red = being looked at, green = done."""
    arr, marks, message = frame
    top = max(arr)
    width = max(4, 640 // len(arr))
    html = "<div style='display:flex;align-items:flex-end;height:220px;gap:1px'>"
    for i, value in enumerate(arr):
        if message == "Sorted!":
            color = "#06d6a0"
        elif i in marks:
            color = "#ef476f"
        else:
            color = "#118ab2"
        label = value if len(arr) <= 20 else ""
        html += (f"<div style='width:{width}px;height:{int(value / top * 200) + 8}px;"
                 f"background:{color};color:white;font-size:10px;text-align:center'>{label}</div>")
    return html + f"</div><p><b>{message}</b></p>"


def board_html(frame):
    """Draw a chess board from a 2D list of 0s and 1s."""
    board, message = frame
    html = "<table style='border-collapse:collapse'>"
    for r in range(len(board)):
        html += "<tr>"
        for c in range(len(board)):
            color = "#f0d9b5" if (r + c) % 2 == 0 else "#b58863"
            queen = "♛" if board[r][c] == 1 else ""
            html += (f"<td style='width:44px;height:44px;text-align:center;font-size:28px;"
                     f"background:{color};color:#111'>{queen}</td>")
        html += "</tr>"
    return html + f"</table><p><b>{message}</b></p>"


def clamp(steps, i):
    """Keep a slider value inside the list of frames."""
    return steps[max(0, min(int(i), len(steps) - 1))]


# ---------------------------------------------------------- sorting tab
def start_sort(algo, kind, size):
    data = make_data(kind, int(size))
    _, stats, steps = run_sort(algo, data)
    info = (f"**{algo}** on {int(size)} items ({kind}): {stats['comparisons']} comparisons, "
            f"{stats['moves']} moves, {len(steps) - 1} frames. Complexity: {COMPLEXITY[algo]}")
    return steps, gr.update(maximum=len(steps) - 1, value=0), bars_html(steps[0]), info


def show_sort(steps, i):
    return bars_html(clamp(steps, i)) if steps else ""


# ------------------------------------------------------ N-Queens tab
def start_queens(n):
    steps, stats, solved = solve_n_queens(int(n))
    outcome = "Solved" if solved else "No solution"
    info = (f"**{outcome}** for {int(n)} queens: {stats['tried']} positions tried, "
            f"{stats['backtracks']} backtracks, {len(steps) - 1} steps.")
    return steps, gr.update(maximum=len(steps) - 1, value=0), board_html(steps[0]), info


def show_queens(steps, i):
    return board_html(clamp(steps, i)) if steps else ""


# ------------------------------------------------------------------ layout
with gr.Blocks(title="Sorting & Queens Lab") as demo:
    gr.Markdown("# 🧪 Sorting & Queens Lab\nWatch algorithms think, one step at a time. "
                "Run one, then drag the **Step** slider to replay it.")

    with gr.Tab("Sorting Visualizer"):
        with gr.Row():
            algo = gr.Dropdown(list(SORTS), value="Bubble Sort", label="Algorithm")
            kind = gr.Radio(DATA_TYPES, value="Random", label="Kind of data")
            size = gr.Slider(5, 40, value=15, step=1, label="Number of items")
        go = gr.Button("Sort!", variant="primary")
        sort_state = gr.State([])
        sort_step = gr.Slider(0, 1, value=0, step=1, label="Step")
        sort_view, sort_info = gr.HTML(), gr.Markdown()
        go.click(start_sort, [algo, kind, size], [sort_state, sort_step, sort_view, sort_info])
        sort_step.change(show_sort, [sort_state, sort_step], sort_view)

    with gr.Tab("N-Queens (Backtracking)"):
        gr.Markdown("Place N queens so none attack each other. Watch it try, fail, and **backtrack**.")
        n_slider = gr.Slider(4, 8, value=6, step=1, label="Board size N")
        queens_btn = gr.Button("Solve!", variant="primary")
        queens_state = gr.State([])
        queens_step = gr.Slider(0, 1, value=0, step=1, label="Step")
        queens_view, queens_info = gr.HTML(), gr.Markdown()
        queens_btn.click(start_queens, n_slider, [queens_state, queens_step, queens_view, queens_info])
        queens_step.change(show_queens, [queens_state, queens_step], queens_view)

if __name__ == "__main__":
    demo.launch()
