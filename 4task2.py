import tkinter as tk
from tkinter import ttk, messagebox

def allocate_energy():
    """
    Parse demand + source data, perform hourly greedy allocation,
    display results in the Treeview table.
    """
    for item in tree_alloc.get_children():
        tree_alloc.delete(item)

    try:
        demand_lines = hourly_demand_text.get("1.0", tk.END).strip().splitlines()
        demand_data = []
        for line in demand_lines:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 4:
                hour, a_demand, b_demand, c_demand = map(int, parts)
                demand_data.append({
                    "hour": hour,
                    "A": a_demand,
                    "B": b_demand,
                    "C": c_demand
                })

        source_lines = sources_text.get("1.0", tk.END).strip().splitlines()
        sources = []
        for line in source_lines:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 5:
                start_hour, end_hour = map(int, parts[3].split("-"))
                sources.append({
                    "id": parts[0],
                    "type": parts[1],
                    "max_capacity": int(parts[2]),
                    "start": start_hour,
                    "end": end_hour,
                    "cost": float(parts[4])
                })

        for demand_entry in demand_data:
            hour = demand_entry["hour"]

            allocation = {"A": 0, "B": 0, "C": 0}
            remaining = demand_entry.copy()
            remaining.pop("hour")

            available_sources = [
                s for s in sources
                if s["start"] <= hour <= s["end"]
            ]
            available_sources.sort(key=lambda x: x["cost"])

            for source in available_sources:
                capacity_left = source["max_capacity"]
                for district in ["A", "B", "C"]:
                    if remaining[district] > 0 and capacity_left > 0:
                        take = min(remaining[district], capacity_left)
                        allocation[district] += take
                        remaining[district] -= take
                        capacity_left -= take

            tree_alloc.insert("", "end", values=(
                f"Hour {hour}",
                allocation["A"],
                allocation["B"],
                allocation["C"]
            ))

        status_label.config(text="Hourly Allocation Completed", fg=SAGE_ACCENT)

    except Exception as e:
        messagebox.showerror("Error", f"Check input format.\n{e}")
        status_label.config(text="Error in Allocation", fg="#c62828")


SAGE_BG      = "#fafaf0"          
SAGE_CARD    = "#f1f0e2"         
SAGE_ACCENT  = "#558b2f"          
SAGE_DARK    = "#33691e"         
SAGE_TEXT    = "#263238"           
SAGE_DIM     = "#689f38"           
SAGE_BORDER  = "#aed581"          

root = tk.Tk()
root.title("Task 2  \u2502  Hourly Energy Allocation")
root.geometry("800x720")
root.configure(bg=SAGE_BG)


style = ttk.Style()
style.theme_use("clam")
style.configure("Sage.Treeview", background=SAGE_CARD, foreground=SAGE_TEXT,
                fieldbackground=SAGE_CARD, font=("Book Antiqua", 10), rowheight=24)
style.configure("Sage.Treeview.Heading", background=SAGE_ACCENT, foreground="white",
                font=("Book Antiqua", 10, "bold"))
style.map("Sage.Treeview", background=[("selected", SAGE_BORDER)])

hdr = tk.Frame(root, bg=SAGE_ACCENT, height=52)
hdr.pack(fill="x")
hdr.pack_propagate(False)

tk.Label(
    hdr, text="\u2618  Hourly Energy Allocation  \u2502  Task 2",
    font=("Book Antiqua", 14, "bold"), bg=SAGE_ACCENT, fg="white"
).pack(expand=True)


main_frame = tk.Frame(root, bg=SAGE_BG, padx=24, pady=14)
main_frame.pack(fill="both", expand=True)

tk.Label(
    main_frame, text="\u25b8  HOURLY DEMAND  (Hour, A, B, C)",
    font=("Book Antiqua", 10, "bold"), bg=SAGE_BG, fg=SAGE_DARK
).pack(anchor="w")

hourly_demand_text = tk.Text(
    main_frame, height=5, font=("Consolas", 11),
    bg="white", fg=SAGE_TEXT, insertbackground=SAGE_TEXT,
    relief="solid", bd=1, highlightthickness=0,
    padx=10, pady=6
)
hourly_demand_text.pack(fill="x", pady=(4, 10))
hourly_demand_text.insert(tk.END, "6, 20, 15, 25\n7, 18, 20, 22\n8, 25, 15, 20")

tk.Label(
    main_frame, text="\u25b8  ENERGY SOURCES  (ID, Type, MaxCap, Start-End, Cost)",
    font=("Book Antiqua", 10, "bold"), bg=SAGE_BG, fg=SAGE_DARK
).pack(anchor="w")

sources_text = tk.Text(
    main_frame, height=5, font=("Consolas", 11),
    bg="white", fg=SAGE_TEXT, insertbackground=SAGE_TEXT,
    relief="solid", bd=1, highlightthickness=0,
    padx=10, pady=6
)
sources_text.pack(fill="x", pady=(4, 14))
sources_text.insert(
    tk.END,
    "S1, Solar, 50, 6-18, 1.0\nS2, Hydro, 40, 0-23, 1.5\nS3, Diesel, 60, 17-23, 3.0"
)

tk.Button(
    main_frame, text="\u25b6  ALLOCATE ENERGY",
    font=("Book Antiqua", 12, "bold"),
    bg=SAGE_ACCENT, fg="white", activebackground=SAGE_DARK,
    relief="flat", cursor="hand2", padx=24, pady=10,
    command=allocate_energy
).pack(fill="x", pady=10)


tk.Label(
    main_frame, text="\u25b8  ALLOCATION RESULTS",
    font=("Book Antiqua", 10, "bold"), bg=SAGE_BG, fg=SAGE_DIM
).pack(anchor="w", pady=(10, 0))

columns = ("hour", "A", "B", "C")
tree_alloc = ttk.Treeview(
    main_frame, columns=columns, show="headings",
    height=8, style="Sage.Treeview"
)
for col, header_text in zip(columns, ["Hour", "Sector A", "Sector B", "Sector C"]):
    tree_alloc.heading(col, text=header_text)
    tree_alloc.column(col, width=160, anchor="center")
tree_alloc.pack(fill="x", pady=5)

status_label = tk.Label(
    root, text="Ready", font=("Book Antiqua", 9),
    bg=SAGE_BG, fg=SAGE_DIM
)
status_label.pack(pady=8)

root.mainloop()
