import tkinter as tk
from tkinter import ttk, messagebox

def max_profit(max_trades: int, daily_prices: list[int]) -> int:
    """
    Maximum profit from at most *max_trades* buy-sell cycles.

    Args:
        max_trades:    Cap on complete transactions.
        daily_prices:  Chronological prices in NPR.

    Returns:
        Best achievable profit.
    """

    if not daily_prices or max_trades == 0:
        return 0

    num_days = len(daily_prices)

    if max_trades >= num_days // 2:
        total_profit = 0
        for day in range(1, num_days):
            if daily_prices[day] > daily_prices[day - 1]:
                total_profit += daily_prices[day] - daily_prices[day - 1]
        return total_profit

    buy = [-float('inf')] * (max_trades + 1)
    sell = [0] * (max_trades + 1)

    for price in daily_prices:
        for t in range(1, max_trades + 1):
            buy[t] = max(buy[t], sell[t - 1] - price)
            sell[t] = max(sell[t], buy[t] + price)
    return sell[max_trades]

def calculate_profit():
    """Validate input, run DP, update the interface."""
    try:
        k = int(trades_entry.get())
        prices_str = prices_entry.get()
        prices = [
            int(p.replace(",", "").strip())
            for p in prices_str.split(",")
            if p.strip()
        ]
        if not prices:
            raise ValueError("Empty prices")

        profit = max_profit(k, prices)
        result_label.config(text=f"NPR {profit:,}", fg=CYBER_CYAN)
        status_label.config(text="Computation complete.", fg=CYBER_DIM)
    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numbers.\nFormat: 2000,4000,1000"
        )
        status_label.config(text="Error: invalid input.", fg="#ff1744")

CYBER_BG      = "#0a0a0a"          
CYBER_CARD    = "#141414"          
CYBER_CYAN    = "#00e5ff"           
CYBER_DIM     = "#4dd0e1"          
CYBER_TEXT    = "#e0f7fa"          
CYBER_BORDER  = "#006064"          
CYBER_GLOW    = "#18ffff"          

root = tk.Tk()
root.title("AgriTrade  \u2502  Profit Engine")
root.geometry("520x560")
root.configure(bg=CYBER_BG)
tk.Frame(root, bg=CYBER_CYAN, height=3).pack(fill="x")

hdr = tk.Frame(root, bg=CYBER_BG, pady=14)
hdr.pack(fill="x")

tk.Label(
    hdr, text="\u25c8  AGRITRADE PROFIT ENGINE",
    font=("Lucida Console", 15, "bold"), bg=CYBER_BG, fg=CYBER_CYAN
).pack()

tk.Label(
    hdr, text="Dynamic Programming  |  K-Transaction Limit",
    font=("Lucida Console", 8), bg=CYBER_BG, fg=CYBER_DIM
).pack(pady=(2, 0))

body = tk.Frame(root, bg=CYBER_BG, padx=36, pady=6)
body.pack(fill="both", expand=True)

tk.Label(
    body, text="MAX TRADES (K)", font=("Lucida Console", 9, "bold"),
    bg=CYBER_BG, fg=CYBER_DIM
).pack(anchor="w")

trades_entry = tk.Entry(
    body, font=("Lucida Console", 12), bg=CYBER_CARD,
    fg=CYBER_GLOW, insertbackground=CYBER_GLOW, relief="flat",
    highlightthickness=1, highlightbackground=CYBER_BORDER
)
trades_entry.pack(fill="x", pady=(4, 14), ipady=6)
trades_entry.insert(0, "2")

tk.Label(
    body, text="PRICE SEQUENCE  (comma separated)",
    font=("Lucida Console", 9, "bold"), bg=CYBER_BG, fg=CYBER_DIM
).pack(anchor="w")

prices_entry = tk.Entry(
    body, font=("Lucida Console", 12), bg=CYBER_CARD,
    fg=CYBER_GLOW, insertbackground=CYBER_GLOW, relief="flat",
    highlightthickness=1, highlightbackground=CYBER_BORDER
)
prices_entry.pack(fill="x", pady=(4, 20), ipady=6)
prices_entry.insert(0, "2000,4000,1000")

btn_wrapper = tk.Frame(body, bg=CYBER_CYAN, padx=1, pady=1)
btn_wrapper.pack(fill="x")

tk.Button(
    btn_wrapper, text="\u25b6  CALCULATE PROFIT",
    font=("Lucida Console", 11, "bold"),
    bg=CYBER_BG, fg=CYBER_CYAN,
    activebackground=CYBER_CARD, activeforeground=CYBER_GLOW,
    relief="flat", cursor="hand2", pady=10, command=calculate_profit
).pack(fill="x")

res_border = tk.Frame(body, bg=CYBER_CYAN, padx=1, pady=1)
res_border.pack(fill="x", pady=20)

res_panel = tk.Frame(res_border, bg=CYBER_CARD, pady=22)
res_panel.pack(fill="both")

tk.Label(
    res_panel, text="ESTIMATED PROFIT",
    font=("Lucida Console", 8), bg=CYBER_CARD, fg=CYBER_DIM
).pack()

result_label = tk.Label(
    res_panel, text="NPR 0",
    font=("Lucida Console", 26, "bold"), bg=CYBER_CARD, fg=CYBER_TEXT,
    wraplength=400, justify="center"
)
result_label.pack(pady=(6, 0))

status_label = tk.Label(
    root, text="Ready", font=("Lucida Console", 8),
    bg=CYBER_BG, fg=CYBER_DIM
)
status_label.pack(side="bottom", pady=6)

tk.Frame(root, bg=CYBER_CYAN, height=2).pack(side="bottom", fill="x")

root.mainloop()
