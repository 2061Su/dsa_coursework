import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import math

rescue_graph: dict[str, list[tuple[str, float]]] = {
    "KTM": [("JA", 0.9), ("JB", 0.8)],
    "JA":  [("KTM", 0.9), ("PH", 0.95), ("BS", 0.7)],
    "JB":  [("KTM", 0.8), ("JA", 0.6), ("BS", 0.9)],
    "PH":  [("JA", 0.95), ("BS", 0.85)],
    "BS":  [("JA", 0.7), ("JB", 0.9), ("PH", 0.85)],
}


def safest_path(
    adj_list: dict[str, list[tuple[str, float]]],
    origin: str,
) -> tuple[dict[str, float], dict[str, str]]:
    """
    Compute safest paths from *origin* to all reachable nodes.

    Args:
        adj_list: Adjacency list with (neighbour, probability).
        origin:   Starting node.

    Returns:
        Tuple of (safety_map, predecessor) where safety_map maps
        each node to cumulative safety, and predecessor to parent.
    """

    log_dist: dict[str, float] = {node: float("inf") for node in adj_list}
    log_dist[origin] = 0.0

    predecessor: dict[str, str] = {}
    priority_queue: list[tuple[float, str]] = [(0.0, origin)]

    while priority_queue:
        current_dist, current_node = heapq.heappop(priority_queue)

        for neighbour, prob in adj_list[current_node]:
            edge_weight = -math.log(prob)

            tentative = current_dist + edge_weight
            if tentative < log_dist[neighbour]:
                log_dist[neighbour] = tentative
                predecessor[neighbour] = current_node
                heapq.heappush(priority_queue, (tentative, neighbour))

    safety_map = {node: math.exp(-log_dist[node]) for node in log_dist}
    return safety_map, predecessor


def show_safest_path():
    """Run Dijkstra from the selected source, display results."""
    origin = source_var.get()
    safety_map, predecessor = safest_path(rescue_graph, origin)

    output_text.config(state=tk.NORMAL)
    output_text.delete(1.0, tk.END)

    output_text.insert(tk.END, f"  SAFEST PATHS FROM: {origin}\n", "header_tag")
    output_text.insert(tk.END, "\u2500" * 50 + "\n\n")

    for node in sorted(rescue_graph.keys()):
        route: list[str] = []
        cursor = node
        while cursor != origin:
            route.append(cursor)
            cursor = predecessor.get(cursor, origin)
            if cursor == origin:
                route.append(origin)
                break
        route.reverse()

        path_str = " \u2192 ".join(route)
        output_text.insert(tk.END, f" To {node}:\n", "node_tag")
        output_text.insert(tk.END, f"   Path:   {path_str}\n")
        output_text.insert(tk.END, f"   Safety: {safety_map[node] * 100:.2f}%\n\n", "prob_tag")

    output_text.config(state=tk.DISABLED)


def reset_output():
    """Clear the output area."""
    output_text.config(state=tk.NORMAL)
    output_text.delete(1.0, tk.END)
    output_text.config(state=tk.DISABLED)



REGAL_BG      = "#1a0a2e"        
REGAL_CARD    = "#2d1854"          
REGAL_ACCENT  = "#6a1b9a"          
REGAL_GOLD    = "#ffd600"          
REGAL_TEXT    = "#f3e5f5"         
REGAL_DIM     = "#ce93d8"       

root = tk.Tk()
root.title("RescueRoute  \u2502  Safest Path Finder")
root.geometry("780x660")
root.configure(bg=REGAL_BG)

style = ttk.Style()
style.theme_use("clam")

style.configure("TCombobox", fieldbackground=REGAL_CARD, background="#3c1f6e",
                foreground="white", arrowcolor=REGAL_GOLD)
root.option_add("*TCombobox*Listbox.background", REGAL_CARD)
root.option_add("*TCombobox*Listbox.foreground", "white")
root.option_add("*TCombobox*Listbox.selectBackground", REGAL_ACCENT)
root.option_add("*TCombobox*Listbox.selectForeground", "white")


main_frame = tk.Frame(root, bg=REGAL_BG, padx=30, pady=20)
main_frame.pack(fill=tk.BOTH, expand=True)


tk.Frame(main_frame, bg=REGAL_GOLD, height=4).pack(fill="x")

tk.Label(
    main_frame, text="\u2694  RESCUE ROUTE",
    font=("Candara", 24, "bold"),
    bg=REGAL_BG, fg=REGAL_GOLD
).pack(pady=(14, 0))

tk.Label(
    main_frame, text="Safest Path Analysis  (Dijkstra Algorithm)",
    font=("Candara", 10), bg=REGAL_BG, fg=REGAL_DIM
).pack(pady=(0, 10))

ctrl_border = tk.Frame(main_frame, bg=REGAL_GOLD, padx=2, pady=2)
ctrl_border.pack(fill=tk.X, pady=8)

ctrl = tk.Frame(ctrl_border, bg=REGAL_CARD, padx=16, pady=14)
ctrl.pack(fill="both")

tk.Label(
    ctrl, text="STARTING BASE:", font=("Candara", 10, "bold"),
    bg=REGAL_CARD, fg=REGAL_TEXT
).grid(row=0, column=0, padx=10)

source_var = tk.StringVar(value="KTM")
source_dropdown = ttk.Combobox(
    ctrl, textvariable=source_var,
    values=list(rescue_graph.keys()),
    state="readonly", width=14
)
source_dropdown.grid(row=0, column=1, padx=10)

tk.Button(
    ctrl, text="FIND PATHS", command=show_safest_path,
    bg=REGAL_ACCENT, fg="white", font=("Candara", 10, "bold"),
    relief="flat", padx=16, pady=4, cursor="hand2"
).grid(row=0, column=2, padx=10)

tk.Button(
    ctrl, text="CLEAR", command=reset_output,
    bg="#4a148c", fg="white", font=("Candara", 10),
    relief="flat", padx=12, pady=4, cursor="hand2"
).grid(row=0, column=3, padx=10)

txt_frame = tk.Frame(main_frame, bg=REGAL_BG)
txt_frame.pack(fill=tk.BOTH, expand=True, pady=14)

output_text = tk.Text(
    txt_frame, wrap=tk.WORD, state=tk.DISABLED,
    bg=REGAL_CARD, fg=REGAL_TEXT, font=("Consolas", 11),
    padx=16, pady=16, borderwidth=0,
    highlightthickness=2, highlightbackground=REGAL_GOLD
)
output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

output_text.tag_configure("header_tag", foreground=REGAL_GOLD,
                          font=("Candara", 13, "bold"))
output_text.tag_configure("node_tag", foreground="#ff6f00",
                          font=("Candara", 11, "bold"))
output_text.tag_configure("prob_tag", foreground="#69f0ae",
                          font=("Consolas", 10, "italic"))

scrollbar = ttk.Scrollbar(txt_frame, command=output_text.yview)
output_text.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

tk.Frame(main_frame, bg=REGAL_GOLD, height=3).pack(fill="x", side="bottom")

root.mainloop()
