from datetime import datetime
from constants import VALID_SPACE_STATUS
from models.parking_ticket import ParkingTicket
from .allocation import AllocationStrategy

class ParkingManager:
    def __init__(self, floors, gates, allocation_strategy):
        self.floors = floors
        self.gates = gates
        self.tickets = []
        self.allocation_strategy = allocation_strategy
        self.ticket_counter = 1

    def _find_gate(self, gate_type, gate_id=None):
        gate_types = {"entry": ["entry", "entrance"],
                      "exit": ["exit"]}
        valid_types = gate_types.get(gate_type, [])
        for gate in self.gates:
            if (gate.gate_type.lower() in valid_types and gate.is_operational
                and (gate_id is None or gate.gate_id == gate_id)):
                return gate
        return None

    def register_vehicle(self, vehicle, gate_id=None):
        gate = self._find_gate("entry", gate_id)
        if gate is None:
            return None
        if not gate.add_to_queue(vehicle):
            return None
        
        processed_vehicle = gate.process_next_vehicle()
        if processed_vehicle is None:
            return None
        
        parking_space = self.allocate_parking_space(processed_vehicle)
        if parking_space is None:
            return None
        return self.create_ticket(processed_vehicle, parking_space, vehicle.entry_time)

    def find_reserved_spaces(self, license_plate):
        normalized_plate = license_plate.strip().upper()
        reserved_spaces = []
        for floor in self.floors:
            for space in floor.parking_spaces:
                if (space.status == VALID_SPACE_STATUS[2] and space.reserved_vehicle
                    and space.reserved_vehicle.strip().upper() == normalized_plate):
                    reserved_spaces.append(space)
        return reserved_spaces

    def allocate_parking_space(self, vehicle):
        reserved_spaces = self.find_reserved_spaces(vehicle.license_plate)
        if reserved_spaces:
            for space in reserved_spaces:
                if space.assign_vehicle(vehicle):
                    return space
            return None

        available_spaces = []
        for floor in self.floors:
            available_spaces.extend(floor.find_available_spaces(vehicle))
        if not available_spaces:
            return None

        selected_space = self.allocation_strategy.select_space(vehicle, available_spaces)
        if selected_space is None:
            return None
        if selected_space.assign_vehicle(vehicle):
            return selected_space
        return None

    def reserve_parking_space(self, spot_id, license_plate):
        for floor in self.floors:
            for space in floor.parking_spaces:
                if space.spot_id == spot_id:
                    return space.reserve_space(license_plate.strip().upper())
        return False

    def create_ticket(self, vehicle, space, entry_time=None):
        if entry_time is None:
            entry_time = datetime.now()
        ticket = ParkingTicket(ticket_id=self.ticket_counter, vehicle=vehicle,
                               parking_space=space, entry_time=entry_time)
        self.tickets.append(ticket)
        self.ticket_counter += 1
        return ticket

    def process_vehicle_exit(self, ticket, exit_time=None, gate_id=None):
        if ticket not in self.tickets:
            return None
        if ticket.exit_time is not None:
            return None

        gate = self._find_gate("exit", gate_id)
        if gate is None:
            return None
        if gate.get_queue_count() > 0:
            return None
        if not gate.add_to_queue(ticket.vehicle):
            return None

        processed_vehicle = gate.process_next_vehicle()
        if processed_vehicle is not ticket.vehicle:
            return None
        if exit_time is None:
            exit_time = datetime.now()

        ticket.exit_time = exit_time
        ticket.total_cost = ticket.calculate_fee()
        ticket.parking_space.release_space()
        return ticket.total_cost

    def change_strategy(self, strategy):
        if not isinstance(strategy, AllocationStrategy):
            raise TypeError("ERROR: Invalid strategy")
        self.allocation_strategy = strategy

    def get_parking_status(self):
        status = {"total_capacity": 0,
                  "available": 0,
                  "occupied": 0,
                  "reserved": 0,
                  "occupancy_rate": 0,
                  "floors": {}}

        for floor in self.floors:
            total = len(floor.parking_spaces)
            available = floor.get_available_count()
            occupied = floor.get_occupied_count()
            reserved = floor.get_reserved_count()

            status["total_capacity"] += total
            status["available"] += available
            status["occupied"] += occupied
            status["reserved"] += reserved

            status["floors"][floor.floor_number] = {"total": total,
                                                    "available": available,
                                                    "occupied": occupied,
                                                    "reserved": reserved,
                                                    "occupancy_rate": floor.get_occupancy_rate(),
                                                    "floor_status": floor.get_floor_status()}
        if status["total_capacity"] > 0:
            status["occupancy_rate"] = (status["occupied"] / status["total_capacity"]) * 100
        return status