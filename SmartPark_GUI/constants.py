VALID_VEHICLE_TYPES = ["motorcycle", "car", "truck"]
VALID_SPACE_STATUS = ["available", "occupied", "reserved"]

CELL_ROAD = 0
CELL_VEHICLE_MAP = {1: VALID_VEHICLE_TYPES[0],
                    2: VALID_VEHICLE_TYPES[1],
                    3: VALID_VEHICLE_TYPES[2]}
CELL_ENTRY_GATE = 4
CELL_EXIT_GATE = 5