from constants import VALID_SPACE_STATUS

class ParkingFloor:
    def __init__(self, floor_number):
        self.floor_number = floor_number
        self.parking_spaces = []

    def add_parking_space(self, space):
        space.floor_number = self.floor_number
        self.parking_spaces.append(space)

    def reserve_parking_space(self, spot_id, license_plate):
        for floor in self.parking_spaces:
            for space in floor.parking_spaces:
                if space.spot_id == spot_id:
                    return space.reserve_space(license_plate)
        return False

    def find_available_spaces(self, vehicle):
        return [space for space in self.parking_spaces if space.is_compatible(vehicle)]

    def get_available_count(self):
        return sum(1 for space in self.parking_spaces if space.status == VALID_SPACE_STATUS[0])

    def get_occupied_count(self):
        return sum(1 for space in self.parking_spaces if space.status == VALID_SPACE_STATUS[1])

    def get_reserved_count(self):
        return sum(1 for space in self.parking_spaces if space.status == VALID_SPACE_STATUS[2])

    def get_occupancy_rate(self):
        if not self.parking_spaces:
            return 0
        occupied = self.get_occupied_count()
        return (occupied / len(self.parking_spaces)) * 100

    def get_floor_status(self):
        occupancy_rate = self.get_occupancy_rate()
        if occupancy_rate == 0:
            return "empty"
        elif occupancy_rate < 20:
            return "almost empty"
        elif occupancy_rate < 40:
            return "2/5 full"
        elif occupancy_rate < 60:
            return "half full"
        elif occupancy_rate <= 80:
            return "4/5 full"
        else:
            return "full"