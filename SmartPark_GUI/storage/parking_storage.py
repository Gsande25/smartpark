import csv
from pathlib import Path

class ParkingStorage:
    def __init__(self, directory="output_data"):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)

    def export_ticket_history_csv(self, tickets):
        completed_tickets = [ticket.get_ticket_info() for ticket in tickets if ticket.exit_time is not None]
        file_path = self.directory / "ticket_history.csv"
        fieldnames = ["ticket_id", "license_plate", "vehicle_type", "spot_id", "floor_number", "entry_time", "exit_time", "total_cost"]

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            if completed_tickets:
                writer.writerows(completed_tickets)
        return file_path

    def export_occupancy_csv(self, parking_manager):
        occupancy_report = parking_manager.get_parking_status()
        file_path = self.directory / "occupancy_report.csv"
        with open(file_path, "w", newline="", encoding="utf-8") as file:
            fieldnames = ["floor_number", "total", "available", "occupied", "reserved", "occupancy_rate", "floor_status"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for floor_number, floor_data in occupancy_report["floors"].items():
                writer.writerow({"floor_number": floor_number, **floor_data})
        return file_path