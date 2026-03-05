
import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque


capacity_graph: dict[str, dict[str, int]] = {
    "KTM": {"JA": 10, "JB": 15},
    "JA":  {"KTM": 0, "PH": 8, "BS": 5},
    "JB":  {"KTM": 0, "JA": 4, "BS": 12},
    "PH":  {"JA": 8, "BS": 6},
    "BS":  {"JA": 5, "JB": 12, "PH": 6},
}



def bfs_augmenting(
    residual: dict[str, dict[str, int]],
    source: str,
    sink: str,
    predecessor: dict[str, str],
) -> bool:
    """
    BFS for an augmenting path in the residual graph.

    Args:
        residual:    Residual capacity graph.
        source:      Start node.
        sink:        Target node.
        predecessor: Filled with parent pointers if path found.

    Returns:
        True when an augmenting path from source to sink exists.
    """
    visited: set[str] = set()
    queue: deque[str] = deque([source])
    visited.add(source)

    while queue:
        current = queue.popleft()
        for neighbour in residual.get(current, {}):
            if neighbour not in visited and residual[current][neighbour] > 0:
                visited.add(neighbour)
                predecessor[neighbour] = current
                if neighbour == sink:
                    return True
                queue.append(neighbour)

    return False

def edmonds_karp(
    cap: dict[str, dict[str, int]],
    source: str,
    sink: str,
) -> int:
    """
    Maximum flow from *source* to *sink* via Edmonds-Karp.

    Args:
        cap:    Original capacity graph (not modified).
        source: Source node identifier.
        sink:   Sink node identifier.

    Returns:
        Maximum flow value (trucks per hour).
    """

    residual: dict[str, dict[str, int]] = {
        node: dict(edges) for node, edges in cap.items()
    }

    total_flow: int = 0

    while True:
        predecessor: dict[str, str] = {}
        if not bfs_augmenting(residual, source, sink, predecessor):
            break   

        bottleneck = float("inf")
        node = sink
        while node != source:
            bottleneck = min(bottleneck, residual[predecessor[node]][node])
            node = predecessor[node]

        node = sink
        while node != source:
            parent = predecessor[node]
            residual[parent][node] -= bottleneck
            residual[node][parent] = residual.get(node, {}).get(parent, 0) + bottleneck
            node = parent

        total_flow += bottleneck

    return total_flow


def calculate_max_flow():
    """Validate inputs, run Edmonds-Karp, display result."""
    src = source_var.get()
    dst = sink_var.get()

    if src not in capacity_graph or dst not in capacity_graph:
        messagebox.showerror("Selection Error", "Please select valid locations.")
        return
    if src == dst:
        messagebox.showwarning("Logic Error", "Source and Destination cannot be the same.")
        return

    flow_result = edmonds_karp(capacity_graph, src, dst)

    res_title_lbl.config(text=f"OPTIMIZED THROUGHPUT:  {src} \u2192 {dst}")
    res_value_lbl.config(text=f"{flow_result}  Trucks / Hour")


CLAY_BG     = "#2b1c17"          
CLAY_CARD   = "#3e2723"        
CLAY_CRIM   = "#c62828"          
CLAY_FIRE   = "#ff5252"          
CLAY_TEXT   = "#efebe9"           
CLAY_DIM    = "#bcaaa4"          

root = tk.Tk()
root.title("RescueRoute  \u2502  Throughput Optimizer")
root.geometry("700x540")
root.configure(bg=CLAY_BG)

style = ttk.Style()
style.theme_use("clam")

style.configure("TCombobox", fieldbackground=CLAY_CARD, background=CLAY_CRIM,
                foreground="white", arrowcolor=CLAY_FIRE)
root.option_add("*TCombobox*Listbox.background", CLAY_CARD)
root.option_add("*TCombobox*Listbox.foreground", "white")
root.option_add("*TCombobox*Listbox.selectBackground", CLAY_CRIM)
root.option_add("*TCombobox*Listbox.selectForeground", "white")


shell = tk.Frame(root, bg=CLAY_BG, padx=36, pady=24)
shell.pack(fill=tk.BOTH, expand=True)

tk.Frame(shell, bg=CLAY_FIRE, height=5).pack(fill="x")

hdr = tk.Frame(shell, bg=CLAY_CARD, padx=24, pady=14)
hdr.pack(fill="x")

tk.Label(
    hdr, text="\U0001f6e1  THROUGHPUT OPTIMIZER",
    font=("Franklin Gothic Medium", 20, "bold"),
    bg=CLAY_CARD, fg=CLAY_FIRE
).pack(anchor="w")

tk.Label(
    hdr, text="Maximum logistics flow between rescue bases  (Edmonds-Karp)",
    font=("Franklin Gothic Medium", 9),
    bg=CLAY_CARD, fg=CLAY_DIM
).pack(anchor="w")


ctrl_wrapper = tk.Frame(shell, bg=CLAY_CRIM, padx=2, pady=2)
ctrl_wrapper.pack(fill="x", pady=(16, 0))

ctrl = tk.Frame(ctrl_wrapper, bg=CLAY_CARD, padx=20, pady=16)
ctrl.pack(fill="both")
ctrl.columnconfigure(1, weight=1)
ctrl.columnconfigure(3, weight=1)

tk.Label(
    ctrl, text="SOURCE", font=("Franklin Gothic Medium", 9, "bold"),
    bg=CLAY_CARD, fg=CLAY_FIRE
).grid(row=0, column=0, sticky="w", padx=(0, 8))

source_var = tk.StringVar(value="KTM")
ttk.Combobox(
    ctrl, textvariable=source_var,
    values=list(capacity_graph.keys()),
    state="readonly", width=12
).grid(row=0, column=1, sticky="w")

tk.Label(
    ctrl, text="DESTINATION", font=("Franklin Gothic Medium", 9, "bold"),
    bg=CLAY_CARD, fg=CLAY_FIRE
).grid(row=0, column=2, sticky="w", padx=(24, 8))

sink_var = tk.StringVar(value="BS")
ttk.Combobox(
    ctrl, textvariable=sink_var,
    values=list(capacity_graph.keys()),
    state="readonly", width=12
).grid(row=0, column=3, sticky="w")

btn_row = tk.Frame(shell, bg=CLAY_BG)
btn_row.pack(fill="x", pady=16)

tk.Button(
    btn_row, text="\u25b6  COMPUTE MAX FLOW",
    command=calculate_max_flow,
    bg=CLAY_CRIM, fg="white",
    font=("Franklin Gothic Medium", 11, "bold"),
    relief="flat", padx=20, pady=8, cursor="hand2",
    activebackground=CLAY_FIRE, activeforeground="white"
).pack(side="left", expand=True, fill="x")

res_outer = tk.Frame(shell, bg=CLAY_CRIM, padx=2, pady=2)
res_outer.pack(fill="both", expand=True, pady=(0, 6))

res = tk.Frame(res_outer, bg=CLAY_CARD, padx=28, pady=28)
res.pack(fill="both", expand=True)

res_title_lbl = tk.Label(
    res, text="AWAITING INPUT",
    font=("Franklin Gothic Medium", 10, "bold"),
    bg=CLAY_CARD, fg=CLAY_DIM
)
res_title_lbl.pack()

res_value_lbl = tk.Label(
    res, text="0  Units",
    font=("Franklin Gothic Medium", 26, "bold"),
    bg=CLAY_CARD, fg=CLAY_FIRE
)
res_value_lbl.pack(pady=12)

tk.Frame(shell, bg=CLAY_FIRE, height=4).pack(fill="x", side="bottom")

root.mainloop()
