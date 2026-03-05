import tkinter as tk
from tkinter import ttk, messagebox
import threading
import requests
import time

API_KEY = "5a912e47afdd479eb39154741260302"
CITIES  = ["Kathmandu", "Pokhara", "Biratnagar", "Nepalgunj, NP", "Dhangadhi"]


class WeatherApp:
    """
    Multi-threaded weather dashboard: fetch data for Nepali cities,
    show it in a table, benchmark sequential vs parallel latency.

    Args:
        root_window: The top-level tkinter window.
    """

    def __init__(self, root_window):
        self.root = root_window
        self.root.title("Weather Collector  \u2502  Threaded")
        self.root.geometry("1160x720")


        OCEAN_BG   = "#e8dcc8"        
        OCEAN_CARD = "#f5f0e6"       
        OCEAN_BLUE = "#0277bd"       
        OCEAN_DEEP = "#01579b"       
        OCEAN_TEXT = "#1a237e"       
        OCEAN_DIM  = "#4fc3f7"        

        self.root.configure(bg=OCEAN_BG)

        self.gui_lock = threading.Lock()

        hdr = tk.Frame(root_window, bg=OCEAN_BLUE, height=58)
        hdr.pack(fill=tk.X)
        hdr.pack_propagate(False)
        tk.Label(
            hdr, text="\u2601  Parallel Weather Collector",
            font=("Tahoma", 17, "bold"),
            bg=OCEAN_BLUE, fg="white"
        ).pack(expand=True)

        self.fetch_btn = tk.Button(
            root_window, text="START DATA COLLECTION",
            command=self.start_fetching,
            bg=OCEAN_DEEP, fg="white",
            font=("Tahoma", 11, "bold"),
            padx=30, pady=10, relief="raised", bd=2, cursor="hand2",
            activebackground=OCEAN_BLUE
        )
        self.fetch_btn.pack(pady=16)

        dash = tk.Frame(root_window, bg=OCEAN_BG)
        dash.pack(fill=tk.BOTH, expand=True, padx=24, pady=10)

        tbl_frame = tk.LabelFrame(
            dash, text="  Weather Results  ",
            bg=OCEAN_CARD, fg=OCEAN_DEEP, padx=10, pady=10,
            font=("Tahoma", 10, "bold"),
            relief="groove", bd=2
        )
        tbl_frame.place(relx=0, rely=0, relwidth=0.52, relheight=0.92)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Ocean.Treeview", background=OCEAN_CARD,
                        foreground=OCEAN_TEXT,
                        fieldbackground=OCEAN_CARD,
                        font=("Tahoma", 10), rowheight=24)
        style.configure("Ocean.Treeview.Heading",
                        background=OCEAN_BLUE,
                        foreground="white",
                        font=("Tahoma", 10, "bold"))
        style.map("Ocean.Treeview", background=[("selected", OCEAN_DIM)])

        columns = ("City", "Temp", "Humidity", "Pressure")
        self.tree = ttk.Treeview(
            tbl_frame, columns=columns,
            show="headings", style="Ocean.Treeview"
        )
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        self.tree.pack(fill=tk.BOTH, expand=True)

        chart_frame = tk.LabelFrame(
            dash, text="  Latency Comparison (ms)  ",
            bg=OCEAN_CARD, fg=OCEAN_DEEP, padx=10, pady=10,
            font=("Tahoma", 10, "bold"),
            relief="groove", bd=2
        )
        chart_frame.place(relx=0.55, rely=0, relwidth=0.45, relheight=0.92)

        self.canvas = tk.Canvas(chart_frame, bg=OCEAN_CARD, highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self._OCEAN_BLUE = OCEAN_BLUE
        self._OCEAN_DIM  = OCEAN_DIM
        self._OCEAN_TEXT = OCEAN_TEXT


    def fetch_city_worker(self, city: str):
        """
        Thread-safe: fetch weather for one city, insert into table.

        Args:
            city: City name for the API query.
        """
        try:
            url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"
            response = requests.get(url, timeout=7).json()

            temperature = f"{response['current']['temp_c']}C"
            humidity = f"{response['current']['humidity']}%"
            pressure = f"{response['current']['pressure_mb']} hPa"

            with self.gui_lock:
                self.tree.insert("", tk.END, values=(city, temperature, humidity, pressure))
        except Exception:
            with self.gui_lock:
                self.tree.insert("", tk.END, values=(city, "Error", "---", "---"))


    def start_fetching(self):
        """Reset UI, kick off benchmark in background thread."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.canvas.delete("all")

        self.fetch_btn.config(state=tk.DISABLED, text="COLLECTING...")
        threading.Thread(target=self.run_benchmark, daemon=True).start()


    def run_benchmark(self):
        """
        Sequential vs parallel timing, then update chart.
        Updates the canvas bar chart on the main thread.
        """

        start_seq = time.perf_counter()
        for city in CITIES:
            try:
                requests.get(
                    f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}",
                    timeout=7
                )
            except Exception:
                pass
        sequential_ms = (time.perf_counter() - start_seq) * 1000

        start_par = time.perf_counter()
        threads = [
            threading.Thread(target=self.fetch_city_worker, args=(city,))
            for city in CITIES
        ]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        parallel_ms = (time.perf_counter() - start_par) * 1000

        self.root.after(0, lambda: self.draw_detailed_chart(sequential_ms, parallel_ms))
        self.root.after(0, lambda: self.fetch_btn.config(
            state=tk.NORMAL, text="START DATA COLLECTION"
        ))

   

    def draw_detailed_chart(self, seq_time: float, par_time: float):
        """
        Side-by-side bar chart: sequential vs parallel latency.

        Args:
            seq_time: Sequential elapsed time in ms.
            par_time: Parallel elapsed time in ms.
        """
        self.canvas.delete("all")
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()

        max_val = max(seq_time, par_time)
        base_y = canvas_height - 60
        scale = (canvas_height - 120) / max_val if max_val > 0 else 1

        bar_width = 80
        x_seq = canvas_width * 0.25
        x_par = canvas_width * 0.65

        height_seq = seq_time * scale
        self.canvas.create_rectangle(
            x_seq, base_y - height_seq, x_seq + bar_width, base_y,
            fill=self._OCEAN_BLUE, outline="#01579b", width=2
        )
        self.canvas.create_text(
            x_seq + bar_width / 2, base_y + 25,
            text="Sequential", font=("Tahoma", 10, "bold"),
            fill=self._OCEAN_TEXT
        )
        self.canvas.create_text(
            x_seq + bar_width / 2, base_y - height_seq - 15,
            text=f"{int(seq_time)} ms", font=("Tahoma", 9, "bold"),
            fill=self._OCEAN_BLUE
        )

        height_par = par_time * scale
        self.canvas.create_rectangle(
            x_par, base_y - height_par, x_par + bar_width, base_y,
            fill=self._OCEAN_DIM, outline="#039be5", width=2
        )
        self.canvas.create_text(
            x_par + bar_width / 2, base_y + 25,
            text="Parallel", font=("Tahoma", 10, "bold"),
            fill=self._OCEAN_TEXT
        )
        self.canvas.create_text(
            x_par + bar_width / 2, base_y - height_par - 15,
            text=f"{int(par_time)} ms", font=("Tahoma", 9, "bold"),
            fill=self._OCEAN_DIM
        )



if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
