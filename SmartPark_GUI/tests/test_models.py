from datetime import datetime, timedelta
import pytest
from models import ( Car, Motorcycle, ParkingFloor, ParkingGate, ParkingSpace, ParkingTicket, Truck)

def test_vehicle_subclasses_and_dimensions():
    moto = Motorcycle("V1", "M-101", length=2.0, width=0.8)
    car = Car("V2", "C-202", length=4.5, width=1.8)
    truck = Truck("V3", "T-303", length=8.0, width=2.5)

    assert moto.get_vehicle_type() == "motorcycle"
    assert moto.hourly_rate == 2000
    assert moto.size == pytest.approx(1.6)

    assert car.get_vehicle_type() == "car"
    assert car.hourly_rate == 5000
    assert car.size == pytest.approx(8.1)

    assert truck.get_vehicle_type() == "truck"
    assert truck.hourly_rate == 10000
    assert truck.size == pytest.approx(20.0)

def test_parking_space_compatibility_and_assignment():
    space = ParkingSpace("A1", size=12.0, floor_number=1, space_type="car", position=(1, 1))
    car = Car("V1", "C-111", length=4.0, width=2.0) # size=8
    oversized_car = Car("V2", "C-222", length=5.0, width=3.0) # size=15
    moto = Motorcycle("V3", "M-333", length=2.0, width=0.8) #size=1.6

    assert space.is_compatible(car) is True
    assert space.is_compatible(oversized_car) is False
    assert space.is_compatible(moto) is False

    assert space.assign_vehicle(car) is True
    assert space.status == "occupied"
    assert car.parking_space is space
    assert space.is_available(car) is False

    assert space.release_space() is True
    assert space.status == "available"
    assert car.parking_space is None

def test_parking_space_reservation():
    space = ParkingSpace("A2", size=12.0, floor_number=1, space_type="car", position=(2, 1))
    reserved_car = Car("V1", "VIP-001", length=4.0, width=2.0)
    other_car = Car("V2", "REG-999", length=4.0, width=2.0)

    assert space.reserve_space("VIP-001") is True
    assert space.status == "reserved"
    assert space.is_compatible(other_car) is False
    assert space.is_compatible(reserved_car) is True

    assert space.assign_vehicle(reserved_car) is True
    assert space.status == "occupied"
    assert space.reserved_vehicle is None

def test_parking_floor_counts_and_status():
    floor = ParkingFloor(floor_number=2)
    s1 = ParkingSpace("B1", 12.0, 0, "car", (0, 0))
    s2 = ParkingSpace("B2", 12.0, 0, "car", (0, 1))
    floor.add_parking_space(s1)
    floor.add_parking_space(s2)

    assert s1.floor_number == 2
    assert floor.get_floor_status() == "empty"

    car = Car("V1", "C-100", 4.0, 2.0)
    s1.assign_vehicle(car)
    assert floor.get_occupied_count() == 1
    assert floor.get_available_count() == 1
    assert floor.get_occupancy_rate() == pytest.approx(50.0)
    assert floor.get_floor_status() == "half full"

def test_parking_gate_queue_and_open_state():
    gate = ParkingGate("G1", "entry", floor_number=1, queue_limit=1)
    car1 = Car("V1", "C-001", 4.0, 2.0)
    car2 = Car("V2", "C-002", 4.0, 2.0)

    assert gate.add_to_queue(car1) is True
    assert gate.add_to_queue(car2) is False

    assert gate.process_next_vehicle() is None

    gate.open_gate()
    assert gate.process_next_vehicle() is car1
    assert gate.get_queue_count() == 0


def test_parking_ticket_fee_calculation():
    entry = datetime(2026, 1, 1, 10, 0, 0)
    car = Car("V1", "C-555", 4.0, 2.0, entry_time=entry)
    space = ParkingSpace("A1", 12.0, 1, "car", (0, 0))
    ticket = ParkingTicket(1, car, space, entry)

    with pytest.raises(ValueError, match="Vehicle hasn't left"):
        ticket.calculate_fee()

    ticket.exit_time = entry + timedelta(hours=1, minutes=10)
    assert ticket.calculate_fee() == 10000

    ticket.exit_time = entry - timedelta(minutes=5)
    with pytest.raises(ValueError, match="Exit time cannot be earlier"):
        ticket.calculate_duration()