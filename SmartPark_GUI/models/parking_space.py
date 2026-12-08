from constants import VALID_SPACE_STATUS

class ParkingSpace:
    def __init__(self, spot_id, size, floor_number, space_type, position, status=VALID_SPACE_STATUS[0], current_vehicle=None, reserved_vehicle=None):
        self.spot_id = spot_id
        self.size = size
        self.floor_number = floor_number
        self.space_type = space_type
        self.position = position
        self.status = status
        self.current_vehicle = current_vehicle
        self.reserved_vehicle = reserved_vehicle

    def is_available(self, vehicle):
        if self.status == VALID_SPACE_STATUS[0]:
            return True
        elif self.status == VALID_SPACE_STATUS[2]:
            return (self.reserved_vehicle is not None and vehicle.license_plate.strip().upper() == self.reserved_vehicle.strip().upper())
        return False

    def is_compatible(self, vehicle):
        if not self.is_available(vehicle):
            return False
        return (self.space_type == vehicle.get_vehicle_type() and vehicle.size <= self.size)

    def assign_vehicle(self, vehicle):
        if not self.is_compatible(vehicle):
            return False
        self.current_vehicle = vehicle
        self.status = VALID_SPACE_STATUS[1]
        self.reserved_vehicle = None
        vehicle.parking_space = self
        return True

    def release_space(self):
        if self.status != VALID_SPACE_STATUS[1]:
            return False
        if self.current_vehicle:
            self.current_vehicle.parking_space = None
        self.current_vehicle = None
        self.status = VALID_SPACE_STATUS[0]
        self.reserved_vehicle = None
        return True

    def reserve_space(self, license_plate):
        if self.status != VALID_SPACE_STATUS[0]:
            return False
        self.status = VALID_SPACE_STATUS[2]
        self.reserved_vehicle = license_plate
        return True

    def get_space_info(self):
        returned_str = f"Spot ID: {self.spot_id} | Size: {self.size} m^2 | Floor: {self.floor_number} | Space type: {self.space_type} | Position: {self.position} | Status: {self.status}"
        if self.status == VALID_SPACE_STATUS[1] and self.current_vehicle:
            returned_str += f" | Occupying vehicle: {self.current_vehicle.license_plate}"
        elif self.status == VALID_SPACE_STATUS[2]:
            returned_str += f" | Reserved vehicle: {self.reserved_vehicle}"
        return returned_str