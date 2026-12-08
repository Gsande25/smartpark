import tkinter as tk
from gui.theme import FONT, COLORS

class SidebarPanel(tk.Frame):
    def __init__(self, parent, floors, on_select_floor):
        super().__init__(parent, bg=COLORS["panel"], padx=14, pady=14)
        self.floors = floors
        self.on_select_floor = on_select_floor
        self.floor_buttons = {}
        self._build_header()
        self._build_floor_selector()
        self._build_legend()

    def _build_header(self):
        tk.Label(self, text="PARKING SIMULATION", font=(FONT["family"], FONT["title"], "bold"),
                 fg="white", bg=COLORS["panel"], anchor="w").pack(fill="x", pady=(0, 12))

    def _build_floor_selector(self):
        floor_card = tk.Frame(self, bg=COLORS["card"], padx=12, pady=10)
        floor_card.pack(fill="x", pady=(0, 10))
        tk.Label(floor_card, text="PILIH LANTAI", font=(FONT["family"], FONT["subheader"], "bold"),
                 fg="#cbd5e1", bg=COLORS["card"], anchor="w").pack(fill="x", pady=(0, 6))
        for floor in self.floors:
            f_num = floor.floor_number
            btn = tk.Button(floor_card, text=f"Floor {f_num}", font=(FONT["family"], FONT["subheader"], "bold"), anchor="w", padx=10, pady=5,
                            relief="flat", cursor="hand2", command=lambda fn=f_num: self.on_select_floor(fn))
            btn.pack(fill="x", pady=2)
            self.floor_buttons[f_num] = btn

    def _build_legend(self):
        legend_card = tk.Frame(self, bg=COLORS["card"], padx=12, pady=10)
        legend_card.pack(fill="x", pady=(0, 10))
        tk.Label(legend_card, text="KETERANGAN", font=(FONT["family"], FONT["subheader"], "bold"), fg="#cbd5e1", bg=COLORS["card"], anchor="w").pack(fill="x", pady=(0, 6))
        
        legend_grid = tk.Frame(legend_card, bg=COLORS["card"])
        legend_grid.pack(fill="x")

        items = [("Road (Jalan)", COLORS["road"]),
                 ("Available (Kosong)", COLORS["available"]),
                 ("Entry Gate (Masuk)", COLORS["entry"]),
                 ("Exit Gate (Keluar)", COLORS["exit"])]
        for idx, (label_text, color) in enumerate(items):
            r, c = divmod(idx, 2)
            cell = tk.Frame(legend_grid, bg=COLORS["card"])
            cell.grid(row=r, column=c, sticky="w", pady=2, padx=2)
            tk.Label(cell, bg=color, width=2, height=1).pack(side="left", padx=(0, 6))
            tk.Label(cell, text=label_text, font=(FONT["family"], FONT["body"]), fg="#f1f5f9", bg=COLORS["card"]).pack(side="left")

    def refresh(self, current_floor_num):
        for f_num, btn in self.floor_buttons.items():
            is_active = (f_num == current_floor_num)
            btn.config(bg=COLORS["accent"] if is_active else COLORS["road"], fg="white")