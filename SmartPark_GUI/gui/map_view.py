import tkinter as tk
from constants import CELL_ENTRY_GATE, CELL_EXIT_GATE, CELL_ROAD
from gui.theme import FONT, COLORS, TYPE_BADGE

class ParkingMapPanel(tk.Frame):
    def __init__(self, parent, floors, gates, grid_by_floor):
        super().__init__(parent, bg=COLORS["panel"], padx=12, pady=10)
        self.floors = floors
        self.gates = gates
        self.grid_by_floor = grid_by_floor
        self.floor_frames = {}
        self.tile_labels = {}
        self.gate_labels = {}
        self._build_header()
        self._build_floor_grids()

    def _build_header(self):
        map_header = tk.Frame(self, bg=COLORS["panel"])
        map_header.pack(fill="x", pady=(0, 6))
        self.floor_title_label = tk.Label(map_header, text="FLOOR 1 MAP", font=(FONT["family"], FONT["header"], "bold"), fg="white", bg=COLORS["panel"])
        self.floor_title_label.pack(side="left")

    def _build_floor_grids(self):
        map_stage = tk.Frame(self, bg=COLORS["bg_dark"])
        map_stage.pack(fill="both", expand=True)
        map_stage.rowconfigure(0, weight=1)
        map_stage.columnconfigure(0, weight=1)

        gate_iter = iter(self.gates)
        for floor in self.floors:
            f_num = floor.floor_number
            frame = tk.Frame(map_stage, bg=COLORS["bg_dark"])
            frame.grid(row=0, column=0, sticky="nsew", padx=12, pady=8)
            self.floor_frames[f_num] = frame
            space_lookup = {s.position: s for s in floor.parking_spaces}
            grid = self.grid_by_floor[f_num]
            for r_idx in range(len(grid)):
                frame.rowconfigure(r_idx, weight=1, uniform="map_row")
            if grid:
                for c_idx in range(len(grid[0])):
                    frame.columnconfigure(c_idx, weight=1, uniform="map_col")

            for y, row in enumerate(grid):
                for x, cell_code in enumerate(row):
                    if cell_code == CELL_ROAD:
                        tk.Label(frame, text="·", bg=COLORS["road"], fg="#64748b",
                                 font=(FONT["family"], FONT["small"])).grid(row=y, column=x, sticky="nsew", padx=3, pady=2)
                    elif cell_code in (CELL_ENTRY_GATE, CELL_EXIT_GATE):
                        gate = next(gate_iter, None)
                        lbl = tk.Label(frame, fg="white", font=(FONT["family"], FONT["small"], "bold"))
                        lbl.grid(row=y, column=x, sticky="nsew", padx=3, pady=2)
                        if gate:
                            self.gate_labels[gate.gate_id] = (lbl, gate)
                    else:
                        space = space_lookup[(x, y)]
                        lbl = tk.Label(frame, fg="white", font=(FONT["family"], FONT["small"], "bold"))
                        lbl.grid(row=y, column=x, sticky="nsew", padx=3, pady=2)
                        self.tile_labels[(f_num, x, y)] = (lbl, space)

    def show_floor(self, floor_num):
        self.floor_frames[floor_num].tkraise()

    def refresh(self, current_floor_num):
        for (lbl, space) in self.tile_labels.values():
            badge = TYPE_BADGE.get(space.space_type, "")
            if space.status == "occupied" and space.current_vehicle:
                subtext = space.current_vehicle.license_plate
            elif space.status == "reserved":
                subtext = f"RES: {space.reserved_vehicle}" if space.reserved_vehicle else "RESERVED"
            else:
                subtext = f"{space.size:.0f} m²"
            lbl.config(text=f"{space.spot_id} [{badge}]\n{subtext}", bg=COLORS[space.status])

        for (lbl, gate) in self.gate_labels.values():
            g_label = "ENTRY" if gate.gate_type.lower() in ("entry", "entrance") else "EXIT"
            state_str = "OPEN" if gate.is_open else "CLOSED"
            bg_color = (COLORS["entry"] if g_label == "ENTRY" and gate.is_open
                        else COLORS["exit"] if g_label == "EXIT" and gate.is_open
                        else COLORS["closed_gate"])
            lbl.config(text=f"{gate.gate_id} [{g_label}]\n{state_str}", bg=bg_color)

        grid = self.grid_by_floor[current_floor_num]
        rows, cols = len(grid), len(grid[0]) if grid else 0
        self.floor_title_label.config(text=f"FLOOR {current_floor_num} MAP ({cols} × {rows})")