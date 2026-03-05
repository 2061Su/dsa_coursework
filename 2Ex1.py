import tkinter as tk
from tkinter import messagebox

class HydroNode:
    """One hydropower station within the network tree."""

    def __init__(self, power: int):
        self.power = power       
        self.left = None          
        self.right = None         
class MaxPowerCalculator:
    """
    Finds the maximum-sum path through a binary tree of
    hydropower stations using a single DFS traversal.
    """

    def __init__(self):
        self.max_power = float('-inf')

    def calculate_max_power(self, node: HydroNode) -> int:
        """
        Entry point: reset tracker, run DFS, return answer.

        Args:
            node: Root of hydro network tree.

        Returns:
            Maximum path sum found anywhere in the tree.
        """
        self.max_power = float('-inf')
        self._compute_max(node)
        return self.max_power

    def _compute_max(self, node: HydroNode) -> int:
        """
        Recursive helper returning best single-branch gain
        from *node* downward; updates global optimum.
        """
        if node is None:
            return 0
        left_gain = max(self._compute_max(node.left), 0)
        right_gain = max(self._compute_max(node.right), 0)
        through_path_sum = node.power + left_gain + right_gain
        self.max_power = max(self.max_power, through_path_sum)
        return node.power + max(left_gain, right_gain)

def calculate():
    """Read inputs, construct tree, display the result."""
    try:
        root_val = int(root_entry.get())
        left_val = int(left_entry.get())
        right_val = int(right_entry.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid integers")
        return

    root_node = HydroNode(root_val)
    root_node.left = HydroNode(left_val)
    root_node.right = HydroNode(right_val)

    calculator = MaxPowerCalculator()
    result = calculator.calculate_max_power(root_node)

    result_label.config(text=f"Max Net Power = {result}")

ARCTIC_BG      = "#f0f4f8"           
ARCTIC_CARD    = "#ffffff"           
ARCTIC_BORDER  = "#b0bec5"          
ARCTIC_ACCENT  = "#1976d2"          
ARCTIC_DARK    = "#263238"          
ARCTIC_MID     = "#546e7a"          
ARCTIC_RESULT  = "#0d47a1"          

window = tk.Tk()
window.title("HydroNet  \u2502  3-Node Analysis")
window.geometry("480x520")
window.configure(bg=ARCTIC_BG)
window.resizable(False, False)


tk.Frame(window, bg=ARCTIC_ACCENT, height=5).pack(fill="x")


header_area = tk.Frame(window, bg=ARCTIC_BG, pady=16)
header_area.pack(fill="x")

tk.Label(
    header_area, text="\u2302  HydroNet Power Analysis",
    font=("Helvetica", 17, "bold"), bg=ARCTIC_BG, fg=ARCTIC_DARK
).pack()

tk.Label(
    header_area, text="Binary Tree  \u2502  3 Nodes",
    font=("Helvetica", 9), bg=ARCTIC_BG, fg=ARCTIC_MID
).pack(pady=(2, 0))


input_wrapper = tk.Frame(window, bg=ARCTIC_BG, padx=32)
input_wrapper.pack(fill="x", pady=(4, 0))

input_card = tk.LabelFrame(
    input_wrapper, text="  Station Power Values  ",
    font=("Helvetica", 9, "bold"), fg=ARCTIC_MID,
    bg=ARCTIC_CARD, padx=20, pady=16,
    relief="groove", bd=2
)
input_card.pack(fill="x")

field_names = ["Root Node", "Left Child", "Right Child"]
field_defaults = ["1", "2", "3"]


def build_field(parent, label_text: str, row: int) -> tk.Entry:
    """Construct a label + entry row inside the card."""
    tk.Label(
        parent, text=label_text, bg=ARCTIC_CARD, fg=ARCTIC_MID,
        font=("Helvetica", 10), anchor="w"
    ).grid(row=row, column=0, sticky="w", pady=7, padx=(0, 12))

    entry = tk.Entry(
        parent, width=12, font=("Helvetica", 11),
        bg="#e8eef3", fg=ARCTIC_DARK, insertbackground=ARCTIC_DARK,
        relief="solid", bd=1, highlightthickness=0
    )
    entry.grid(row=row, column=1, pady=7)
    return entry


root_entry  = build_field(input_card, field_names[0], 0)
left_entry  = build_field(input_card, field_names[1], 1)
right_entry = build_field(input_card, field_names[2], 2)

root_entry.insert(0, field_defaults[0])
left_entry.insert(0, field_defaults[1])
right_entry.insert(0, field_defaults[2])

btn_frame = tk.Frame(window, bg=ARCTIC_BG)
btn_frame.pack(pady=16)

tk.Button(
    btn_frame, text="\u25b6  COMPUTE MAX POWER",
    font=("Helvetica", 11, "bold"),
    bg=ARCTIC_ACCENT, fg="white",
    activebackground="#1565c0", activeforeground="white",
    relief="flat", padx=30, pady=10, cursor="hand2",
    command=calculate
).pack()

result_outer = tk.Frame(window, bg=ARCTIC_BG, padx=32)
result_outer.pack(fill="x")

result_card = tk.Frame(
    result_outer, bg=ARCTIC_CARD, height=80,
    relief="groove", bd=2
)
result_card.pack(fill="x")
result_card.pack_propagate(False)

result_label = tk.Label(
    result_card, text="Waiting for input\u2026",
    font=("Helvetica", 17, "bold"), bg=ARCTIC_CARD, fg=ARCTIC_RESULT,
    wraplength=380, justify="center"
)
result_label.pack(expand=True)

tk.Frame(window, bg=ARCTIC_ACCENT, height=3).pack(side="bottom", fill="x")

window.mainloop()
