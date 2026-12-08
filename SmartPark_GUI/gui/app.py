import tkinter as tk
from gui.map_view import ParkingMapPanel
from gui.sidebar import SidebarPanel
from gui.theme import FONT, COLORS
from services import ParkingManager
from storage import BuildingMapLoader
from services.allocation import NearestSpotStrategy

class ParkingGUI:
    def __init__(self, root, manager, grid_by_floor):
        self.root = root
        self.manager = manager
        self.grid_by_floor = grid_by_floor
        self.current_floor_num = manager.floors[0].floor_number
        self.root.title("Parking Management System - Rough")
        self.root.geometry("1200x720")
        self.root.minsize(960, 600)
        self.root.configure(bg=COLORS["bg_dark"])
        self.root.columnconfigure(0, weight=2, uniform="layout")
        self.root.columnconfigure(1, weight=3, uniform="layout")
        self.root.rowconfigure(0, weight=1)
        self._build_layout()
        self.select_floor(self.current_floor_num)

    def _build_layout(self):
        self.sidebar = SidebarPanel(self.root, self.manager.floors, self.select_floor)
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=(10, 5), pady=10)
        self.map_panel = ParkingMapPanel(self.root, self.manager.floors, self.manager.gates, self.grid_by_floor)
        self.map_panel.grid(row=0, column=1, sticky="nsew", padx=(5, 10), pady=10)

    def select_floor(self, floor_num):
        self.current_floor_num = floor_num
        self.map_panel.show_floor(floor_num)
        self.refresh_ui()

    def refresh_ui(self):
        self.sidebar.refresh(self.current_floor_num)
        self.map_panel.refresh(self.current_floor_num)

def main():
    floors, gates, grid_by_floor = BuildingMapLoader.load_building("parking_data/building_map.csv",
                                                                   "parking_data/space_attributes.csv")
    manager = ParkingManager(floors, gates, NearestSpotStrategy(entry_position=(0, 0)))
    root = tk.Tk()
    ParkingGUI(root, manager, grid_by_floor)
    root.mainloop()