import csv
from constants import (CELL_ENTRY_GATE, CELL_EXIT_GATE, CELL_ROAD, CELL_VEHICLE_MAP, VALID_SPACE_STATUS,)
from models import ParkingFloor, ParkingGate, ParkingSpace

class BuildingMapLoader:
    @staticmethod
    def load_building(map_csv_path, attr_csv_path):
        attributes = {}
        with open(attr_csv_path, "r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                key = (int(row["floor_number"]), int(row["x"]), int(row["y"]))
                if key in attributes:
                    raise ValueError(f"Duplicate attribute entry in CSV for floor={key[0]}, x={key[1]}, y={key[2]}")
                attributes[key] = {"spot_id": row["spot_id"].strip(),
                                   "size": float(row["size"]),
                                   "status": row.get("status", VALID_SPACE_STATUS[0]).strip() or VALID_SPACE_STATUS[0],
                                   "reserved_vehicle": row.get("reserved_vehicle", "").strip() or None,}
        floors = []
        gates = []
        grid_by_floor = {}

        current_floor = None
        current_y = 0
        gate_counter = 1

        with open(map_csv_path, "r", encoding="utf-8") as f:
            for row in csv.reader(f):
                if not row or not row[0].strip():
                    continue

                if row[0].strip().upper() == "FLOOR":
                    floor_num = int(row[1].strip())
                    current_floor = ParkingFloor(floor_number=floor_num)
                    floors.append(current_floor)
                    grid_by_floor[floor_num] = []
                    current_y = 0
                    continue

                if current_floor is None:
                    raise ValueError("Map data found before a 'FLOOR,<number>' header.")

                int_row = [int(cell.strip()) for cell in row if cell.strip() != ""]
                grid_by_floor[current_floor.floor_number].append(int_row)

                for x, cell_code in enumerate(int_row):
                    pos = (x, current_y)
                    key = (current_floor.floor_number, x, current_y)

                    if cell_code == CELL_ROAD:
                        continue

                    elif cell_code in CELL_VEHICLE_MAP:
                        if key not in attributes:
                            raise ValueError(f"Missing attributes in CSV for spot at floor={key[0]}, x={key[1]}, y={key[2]}")
                        meta = attributes[key]
                        space = ParkingSpace(spot_id=meta["spot_id"],
                                             size=meta["size"],
                                             floor_number=current_floor.floor_number,
                                             space_type=CELL_VEHICLE_MAP[cell_code],
                                             position=pos,
                                             status=meta["status"],
                                             reserved_vehicle=meta["reserved_vehicle"],)
                        current_floor.add_parking_space(space)

                    elif cell_code in (CELL_ENTRY_GATE, CELL_EXIT_GATE):
                        gate_type = "entry" if cell_code == CELL_ENTRY_GATE else "exit"
                        gate = ParkingGate(gate_id=f"G{gate_counter}",
                                           gate_type=gate_type,
                                           floor_number=current_floor.floor_number,
                                           queue_limit=5,)
                        gate.open_gate()
                        gates.append(gate)
                        gate_counter += 1

                    else:
                        raise ValueError(f"Unknown cell code '{cell_code}' at floor={key[0]}, x={key[1]}, y={key[2]}")

                current_y += 1

        return floors, gates, grid_by_floor