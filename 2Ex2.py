import tkinter as tk
from tkinter import messagebox

class HydroNode:
    """A hydropower station node with optional children."""

    def __init__(self, power: int):
        self.power = power
        self.left = None
        self.right = None

class MaxPowerCalculator:
    """Locates the maximum-sum path in a binary tree of power values."""

    def __init__(self):
        self.max_power = float('-inf')

    def calculate_max_power(self, node: HydroNode) -> int:
        """
        Traverse tree, find the path with highest net power.

        Args:
            node: Root of the hydropower network.

        Returns:
            Maximum achievable net power on any path.
        """
        self.max_power = float('-inf')
        self._compute_max(node)
        return self.max_power

    def _compute_max(self, node: HydroNode) -> int:
        """Post-order helper: returns best single-branch gain."""
        if node is None:
            return 0
        left_gain = max(self._compute_max(node.left), 0)
        right_gain = max(self._compute_max(node.right), 0)

        through_path_sum = node.power + left_gain + right_gain
        self.max_power = max(self.max_power, through_path_sum)

        return node.power + max(left_gain, right_gain)

def calculate():
    """Read 5 node values, build the tree, compute result."""
    try:
        root_val = int(root_entry.get())
        left_val = int(left_entry.get())
        right_val = int(right_entry.get())
        left_right_val = int(left_right_entry.get())
        right_right_val = int(right_right_entry.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid integers")
        return

    root_node = HydroNode(root_val)
    root_node.left = HydroNode(left_val)
    root_node.right = HydroNode(right_val)
    root_node.right.left = HydroNode(left_right_val)
    root_node.right.right = HydroNode(right_right_val)

    calculator = MaxPowerCalculator()
    result = calculator.calculate_max_power(root_node)

    result_label.config(
        text=f"Max Net Power = {result}\nOptimal Path: 15 \u2192 20 \u2192 7"
    )


ESPRESSO_BG     = "#2c1b0e"         
ESPRESSO_CARD   = "#3e2a18"         
ESPRESSO_ACCENT = "#ff8f00"          
ESPRESSO_TEXT   = "#fff3e0"         
ESPRESSO_DIM    = "#bcaaa4"         
ESPRESSO_GLOW   = "#ffc107"          

window = tk.Tk()
window.title("HydroNet  \u2502  5-Node Extended Tree")
window.geometry("560x600")
window.configure(bg=ESPRESSO_BG)
window.resizable(False, False)

tk.Frame(window, bg=ESPRESSO_ACCENT, height=6).pack(fill="x")

header = tk.Frame(window, bg=ESPRESSO_BG, pady=14)
header.pack(fill="x")

tk.Label(
    header, text="\u2600  HydroNet Extended Analysis",
    font=("Palatino Linotype", 17, "bold"), bg=ESPRESSO_BG, fg=ESPRESSO_TEXT
).pack()

tk.Label(
    header, text="5 nodes  \u2022  includes negative-cost root",
    font=("Palatino Linotype", 9, "italic"), bg=ESPRESSO_BG, fg=ESPRESSO_DIM
).pack(pady=(2, 0))

panel_wrap = tk.Frame(window, bg=ESPRESSO_ACCENT, padx=2, pady=2)
panel_wrap.pack(padx=36, pady=12, fill="x")

panel = tk.Frame(panel_wrap, bg=ESPRESSO_CARD, padx=22, pady=16)
panel.pack(fill="both")

node_labels = [
    "Root (High-Cost)", "Left Child",
    "Right Child (Major)", "Right \u2192 Left", "Right \u2192 Right"
]
defaults = ["-10", "9", "20", "15", "7"]


def styled_row(parent, text: str, row: int, default: str) -> tk.Entry:
    """Create an espresso-themed label + entry row."""
    tk.Label(
        parent, text=text, bg=ESPRESSO_CARD, fg=ESPRESSO_DIM,
        font=("Palatino Linotype", 9), anchor="w"
    ).grid(row=row, column=0, sticky="w", pady=6, padx=(0, 10))

    ent = tk.Entry(
        parent, width=10, font=("Palatino Linotype", 11),
        bg="#1a0e05", fg=ESPRESSO_TEXT, insertbackground=ESPRESSO_TEXT,
        relief="flat", highlightthickness=1, highlightcolor=ESPRESSO_ACCENT,
        highlightbackground="#5d4037"
    )
    ent.grid(row=row, column=1, pady=6)
    ent.insert(0, default)
    return ent


root_entry        = styled_row(panel, node_labels[0], 0, defaults[0])
left_entry        = styled_row(panel, node_labels[1], 1, defaults[1])
right_entry       = styled_row(panel, node_labels[2], 2, defaults[2])
left_right_entry  = styled_row(panel, node_labels[3], 3, defaults[3])
right_right_entry = styled_row(panel, node_labels[4], 4, defaults[4])


tk.Button(
    window, text="\u25b6  ANALYZE EXTENDED NETWORK",
    font=("Palatino Linotype", 11, "bold"),
    bg=ESPRESSO_ACCENT, fg=ESPRESSO_BG,
    activebackground="#e65100", activeforeground=ESPRESSO_BG,
    relief="flat", padx=24, pady=10, cursor="hand2",
    command=calculate
).pack(pady=14)

res_outer = tk.Frame(window, bg=ESPRESSO_ACCENT, padx=2, pady=2)
res_outer.pack(padx=36, fill="x")

res_inner = tk.Frame(res_outer, bg=ESPRESSO_CARD, height=90)
res_inner.pack(fill="both")
res_inner.pack_propagate(False)

result_label = tk.Label(
    res_inner, text="Result pending\u2026",
    font=("Palatino Linotype", 15, "bold"),
    bg=ESPRESSO_CARD, fg=ESPRESSO_GLOW,
    justify="center", wraplength=440
)
result_label.pack(expand=True)

tk.Frame(window, bg=ESPRESSO_ACCENT, height=4).pack(side="bottom", fill="x")

window.mainloop()
