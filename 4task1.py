
import tkinter as tk
from tkinter import ttk, messagebox

def process_data():
    """
    Parse hourly demand and energy source text inputs,
    then populate the matching Treeview tables.
    """
    for item in tree_demand.get_children():
        tree_demand.delete(item)
    for item in tree_source.get_children():
        tree_source.delete(item)

    try:
        demand_lines = hourly_demand_text.get("1.0", tk.END).strip().splitlines()
        for line in demand_lines:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 4:
                hour, sector_a, sector_b, sector_c = map(int, parts)
                total_demand = sector_a + sector_b + sector_c
                tree_demand.insert(
                    "", "end",
                    values=(f"Hour {hour}", sector_a, sector_b, sector_c, total_demand)
                )
        source_lines = sources_text.get("1.0", tk.END).strip().splitlines()
        for line in source_lines:
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 5:
                tree_source.insert(
                    "", "end",
                    values=(parts[0], parts[1], parts[2], parts[3], parts[4])
                )

        status_label.config(text="Data Model Loaded Successfully", fg=MAGE_DIM)
    except Exception as e:
        messagebox.showerror(
            "Format Error",
            "Use: Hour, A, B, C\nAnd: ID, Type, Max, Start-End, Cost"
        )

def run_optimization():
    """
    Greedy energy allocation per hour:
      1. Filter active sources
      2. Sort by unit cost (ascending)
      3. Allocate to each district until demand met or capacity spent
      4. Check +/-10% tolerance
      5. Display source breakdown
    """
    for item in tree_results.get_children():
        tree_results.delete(item)

    try:
        
        source_list = []
        for child in tree_source.get_children():
            vals = tree_source.item(child)["values"]
            start_hour, end_hour = map(int, str(vals[3]).split("-"))
            source_list.append({
                "id": vals[0],
                "type": vals[1],
                "cap": float(vals[2]),
                "start": start_hour,
                "end": end_hour,
                "cost": float(vals[4])
            })

        for child in tree_demand.get_children():
            d_vals = tree_demand.item(child)["values"]
            hour = int(str(d_vals[0]).split()[1])
            districts = {
                "A": float(d_vals[1]),
                "B": float(d_vals[2]),
                "C": float(d_vals[3])
            }

            active_sources = sorted(
                [s for s in source_list if s['start'] <= hour <= s['end']],
                key=lambda x: x['cost']
            )

            source_caps = {s['id']: s['cap'] for s in active_sources}

            allocation = {d: 0 for d in districts}
            breakdown = {d: [] for d in districts}

            for source in active_sources:
                for district in districts:
                    needed = districts[district] - allocation[district]
                    available = source_caps[source['id']]
                    if needed > 0 and available > 0:
                        grab = min(needed, available)
                        allocation[district] += grab
                        source_caps[source['id']] -= grab
                        if grab > 0:
                            readable_name = source['type']
                            breakdown[district].append(
                                f"{readable_name}: {int(grab)}kWh"
                            )

            for district in districts:
                target = districts[district]
                actual = allocation[district]
                fill_pct = (actual / target * 100) if target > 0 else 0
                within_tolerance = "Yes" if 90 <= fill_pct <= 110 else "No"

                tree_results.insert("", "end", values=(
                    f"{hour:02d}:00",
                    district,
                    target,
                    actual,
                    f"{fill_pct:.1f}%",
                    within_tolerance,
                    ", ".join(breakdown[district])
                ))

        status_label.config(text="Optimization Complete", fg=MAGE_DIM)
    except Exception as e:
        messagebox.showerror("Error", f"Processing failed: {e}")


MAGE_BG      = "#1a1a2e"          
MAGE_CARD    = "#16213e"           
MAGE_ACCENT  = "#e91e63"         
MAGE_TEXT    = "#fce4ec"           
MAGE_DIM     = "#f48fb1"           
MAGE_HEAD    = "#880e4f"          

root = tk.Tk()
root.title("Nepal Smart Grid  \u2502  Energy Dispatch")
root.geometry("960x960")
root.configure(bg=MAGE_BG)


style = ttk.Style()
style.theme_use("clam")
style.configure("Grid.Treeview", background=MAGE_CARD, foreground=MAGE_TEXT,
                fieldbackground=MAGE_CARD, font=("Arial", 10), rowheight=24)
style.configure("Grid.Treeview.Heading", background=MAGE_HEAD, foreground="white",
                font=("Arial", 10, "bold"))
style.map("Grid.Treeview", background=[("selected", MAGE_ACCENT)])


hdr = tk.Frame(root, bg=MAGE_ACCENT, height=58)
hdr.pack(fill="x")
hdr.pack_propagate(False)

tk.Label(
    hdr, text="\u26a1  Nepal Smart Grid  \u2014  Energy Dispatch",
    font=("Arial", 15, "bold"), bg=MAGE_ACCENT, fg="white"
).pack(expand=True)


main_frame = tk.Frame(root, bg=MAGE_BG, padx=20)
main_frame.pack(fill="both", expand=True)

tk.Label(
    main_frame, text="\u25b8  HOURLY DEMAND  (Hour, A, B, C)",
    font=("Arial", 10, "bold"), bg=MAGE_BG, fg=MAGE_DIM
).pack(anchor="w", pady=(12, 0))

hourly_demand_text = tk.Text(
    main_frame, height=4, font=("Consolas", 10),
    bg=MAGE_CARD, fg=MAGE_TEXT, insertbackground="white",
    relief="flat", highlightthickness=1, highlightbackground=MAGE_ACCENT,
    padx=8, pady=4
)
hourly_demand_text.pack(fill="x", pady=5)
hourly_demand_text.insert(tk.END, "6, 20, 15, 25\n17, 30, 35, 40\n22, 15, 10, 20")

tk.Label(
    main_frame, text="\u25b8  ENERGY SOURCES  (ID, Type, MaxCap, Start-End, Cost)",
    font=("Arial", 10, "bold"), bg=MAGE_BG, fg=MAGE_DIM
).pack(anchor="w")

sources_text = tk.Text(
    main_frame, height=4, font=("Consolas", 10),
    bg=MAGE_CARD, fg=MAGE_TEXT, insertbackground="white",
    relief="flat", highlightthickness=1, highlightbackground=MAGE_ACCENT,
    padx=8, pady=4
)
sources_text.pack(fill="x", pady=5)
sources_text.insert(
    tk.END,
    "S1, Solar, 50, 6-18, 1.0\nS2, Hydro, 40, 0-24, 1.5\nS3, Diesel, 60, 17-23, 3.0"
)


btn_row = tk.Frame(main_frame, bg=MAGE_BG)
btn_row.pack(fill="x", pady=10)

tk.Button(
    btn_row, text="\u25c9  LOAD DATA MODEL", command=process_data,
    bg=MAGE_HEAD, fg="white", font=("Arial", 10, "bold"),
    relief="flat", width=22, pady=7, cursor="hand2"
).pack(side="left", padx=5)

tk.Button(
    btn_row, text="\u25b6  RUN OPTIMIZATION", command=run_optimization,
    bg=MAGE_ACCENT, fg="white", font=("Arial", 10, "bold"),
    relief="flat", width=22, pady=7, cursor="hand2"
).pack(side="left", padx=5)


tree_demand = ttk.Treeview(
    main_frame, columns=("h", "a", "b", "c", "t"),
    show="headings", height=3, style="Grid.Treeview"
)
for col, txt in zip(("h", "a", "b", "c", "t"),
                    ["Time", "Sec A", "Sec B", "Sec C", "Total"]):
    tree_demand.heading(col, text=txt)
    tree_demand.column(col, width=80, anchor="center")
tree_demand.pack(fill="x", pady=5)


tree_source = ttk.Treeview(
    main_frame, columns=("i", "t", "m", "h", "c"),
    show="headings", height=3, style="Grid.Treeview"
)
for col, txt in zip(("i", "t", "m", "h", "c"),
                    ["ID", "Type", "Max", "Hours", "Cost"]):
    tree_source.heading(col, text=txt)
    tree_source.column(col, width=80, anchor="center")
tree_source.pack(fill="x", pady=5)


tk.Label(
    main_frame, text="\u25b8  TASK 5 :  OPTIMIZED RESULTS TABLE",
    font=("Arial", 10, "bold"), bg=MAGE_BG, fg=MAGE_ACCENT
).pack(anchor="w", pady=(12, 0))

tree_results = ttk.Treeview(
    main_frame,
    columns=("hr", "dst", "dem", "act", "pct", "win", "brk"),
    show="headings", height=8, style="Grid.Treeview"
)
for col, txt in zip(
    ("hr", "dst", "dem", "act", "pct", "win", "brk"),
    ["Hour", "District", "Demand", "Actual", "% Fill", "OK?", "Source Breakdown"]
):
    tree_results.heading(col, text=txt)
    tree_results.column(col, width=90 if col != "brk" else 250, anchor="center")
tree_results.pack(fill="x", pady=10)

status_label = tk.Label(
    root, text="Ready", font=("Arial", 9),
    bg=MAGE_BG, fg=MAGE_DIM
)
status_label.pack(side="bottom", pady=5)

root.mainloop()
