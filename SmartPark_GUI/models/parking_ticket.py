import math

class ParkingTicket:
    def __init__(self, ticket_id, vehicle, parking_space, entry_time):
        self.ticket_id = ticket_id
        self.vehicle = vehicle
        self.parking_space = parking_space
        self.entry_time = entry_time
        self.exit_time = None
        self.total_cost = 0

    def calculate_duration(self):
        if self.exit_time is None:
            raise ValueError("ERROR: Vehicle hasn't left")
        if self.exit_time < self.entry_time:
            raise ValueError("ERROR: Exit time cannot be earlier than entry time")
        return self.exit_time - self.entry_time

    def calculate_fee(self):
        duration = self.calculate_duration()
        total_hours = max(1, math.ceil(duration.total_seconds() / 3600))
        hourly_rate = self.vehicle.hourly_rate
        self.total_cost = total_hours * hourly_rate
        return self.total_cost

    def get_ticket_info(self):
        return {"ticket_id": self.ticket_id,
                "license_plate": self.vehicle.license_plate,
                "vehicle_type": self.vehicle.get_vehicle_type(),
                "spot_id": self.parking_space.spot_id,
                "floor_number": self.parking_space.floor_number,
                "entry_time": self.entry_time.isoformat(),
                "exit_time": (self.exit_time.isoformat() if self.exit_time else None),
                "total_cost": self.total_cost}