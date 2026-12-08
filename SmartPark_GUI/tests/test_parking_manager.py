from datetime import datetime, timedelta
import pytest
from models import Car, Motorcycle, ParkingFloor, ParkingGate, ParkingSpace
from services import ParkingManager
from services import NearestExitStrategy, NearestSpotStrategy

@pytest.fixture
def setup_manager():
    floor1 = ParkingFloor(1)
    floor1.add_parking_space(ParkingSpace("C1", 15.0, 1, "car", (1, 1)))
    floor1.add_parking_space(ParkingSpace("C2", 15.0, 1, "car", (5, 5)))
    floor1.add_parking_space(ParkingSpace("M1", 4.0, 1, "motorcycle", (2, 1)))

    entry_gate = ParkingGate("G-IN", "entry", 1, queue_limit=5)
    exit_gate = ParkingGate("G-OUT", "exit", 1, queue_limit=5)
    entry_gate.open_gate()
    exit_gate.open_gate()

    strategy = NearestSpotStrategy(entry_position=(0, 0))
    manager = ParkingManager([floor1], [entry_gate, exit_gate], strategy)
    return manager, entry_gate, exit_gate

def test_register_and_exit_lifecycle(setup_manager):
    manager, _, _ = setup_manager
    entry_time = datetime(2026, 5, 1, 8, 0, 0)
    car = Car("V1", "B-1234-AA", 4.5, 1.8, entry_time=entry_time)

    ticket = manager.register_vehicle(car)
    assert ticket is not None
    assert ticket.parking_space.spot_id == "C1"
    assert manager.get_parking_status()["occupied"] == 1

    fee = manager.process_vehicle_exit(ticket, exit_time=entry_time + timedelta(hours=3))
    assert fee == 15000
    assert ticket.parking_space.status == "available"
    assert manager.get_parking_status()["occupied"] == 0

def test_closed_gate_blocks_registration(setup_manager):
    manager, entry_gate, _ = setup_manager
    entry_gate.close_gate()

    moto = Motorcycle("V2", "B-9999-MM", 2.0, 0.8)
    assert manager.register_vehicle(moto) is None

def test_reserved_spot_allocated_to_matching_vehicle(setup_manager):
    manager, _, _ = setup_manager
    assert manager.reserve_parking_space("C1", "VIP-777") is True

    regular_car = Car("V1", "REG-111", 4.0, 2.0)
    vip_car = Car("V2", "VIP-777", 4.0, 2.0)

    t1 = manager.register_vehicle(regular_car)
    t2 = manager.register_vehicle(vip_car)

    assert t1.parking_space.spot_id == "C2"
    assert t2.parking_space.spot_id == "C1"

def test_change_strategy(setup_manager):
    manager, _, _ = setup_manager
    new_strategy = NearestExitStrategy(exit_position=(10, 10))
    manager.change_strategy(new_strategy)
    assert manager.allocation_strategy is new_strategy

    with pytest.raises(TypeError, match="Invalid strategy"):
        manager.change_strategy("not_a_strategy")