from models import ParkingFloor, ParkingGate, ParkingSpace
from services import ParkingManager
from services import NearestSpotStrategy

def create_sample_floor(floor_number=1):
    """Creates a pre-populated floor with car and motorcycle spaces."""
    floor = ParkingFloor(floor_number=floor_number)
    floor.add_parking_space(ParkingSpace("C1", 15.0, floor_number, "car", (1, 1)))
    floor.add_parking_space(ParkingSpace("C2", 15.0, floor_number, "car", (5, 5)))
    floor.add_parking_space(ParkingSpace("M1", 4.0, floor_number, "motorcycle", (2, 1)))
    return floor

def create_sample_manager():
    floor = create_sample_floor(floor_number=1)

    entry_gate = ParkingGate("G-IN", "entry", floor_number=1, queue_limit=5)
    exit_gate = ParkingGate("G-OUT", "exit", floor_number=1, queue_limit=5)
    entry_gate.open_gate()
    exit_gate.open_gate()

    strategy = NearestSpotStrategy(entry_position=(0, 0))
    return ParkingManager([floor], [entry_gate, exit_gate], strategy)

__all__ = ["create_sample_floor", "create_sample_manager"]