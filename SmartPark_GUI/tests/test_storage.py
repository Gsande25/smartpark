import csv
from datetime import datetime, timedelta
from models import Car, ParkingFloor, ParkingGate, ParkingSpace
from services import ParkingManager
from storage import ParkingStorage
from services import NearestSpotStrategy

def test_export_ticket_history_and_occupancy(tmp_path):
    floor = ParkingFloor(1)
    floor.add_parking_space(ParkingSpace("C1", 15.0, 1, "car", (1, 1)))
    floor.add_parking_space(ParkingSpace("C2", 15.0, 1, "car", (2, 2)))

    entry_gate = ParkingGate("G1", "entry", 1, 5)
    exit_gate = ParkingGate("G2", "exit", 1, 5)
    entry_gate.open_gate()
    exit_gate.open_gate()

    manager = ParkingManager([floor], [entry_gate, exit_gate], NearestSpotStrategy())
    storage = ParkingStorage(directory=tmp_path)

    t0 = datetime(2026, 6, 1, 9, 0, 0)
    completed_car = Car("V1", "DONE-01", 4.0, 2.0, entry_time=t0)
    active_car = Car("V2", "STAY-02", 4.0, 2.0, entry_time=t0)

    ticket1 = manager.register_vehicle(completed_car)
    manager.register_vehicle(active_car)
    manager.process_vehicle_exit(ticket1, exit_time=t0 + timedelta(hours=2))

    csv_tickets_path = storage.export_ticket_history_csv(manager.tickets)

    with open(csv_tickets_path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 1
    assert rows[0]["license_plate"] == "DONE-01"
    assert rows[0]["total_cost"] == "10000"

    csv_occ_path = storage.export_occupancy_csv(manager)

    with open(csv_occ_path, encoding="utf-8") as f:
        occ_rows = list(csv.DictReader(f))
    assert len(occ_rows) == 1
    assert occ_rows[0]["floor_number"] == "1"
    assert occ_rows[0]["occupied"] == "1"
    assert occ_rows[0]["available"] == "1"