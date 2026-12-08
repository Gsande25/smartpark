class ParkingGate:
    def __init__(self, gate_id, gate_type, floor_number, queue_limit, is_operational=True):
        self.gate_id = gate_id
        self.gate_type = gate_type
        self.floor_number = floor_number
        self.queue_limit = queue_limit
        self.is_operational = is_operational
        self.is_open = False
        self.vehicle_queue = []

    def add_to_queue(self, vehicle):
        if not self.is_operational:
            return False
        if len(self.vehicle_queue) >= self.queue_limit:
            return False
        self.vehicle_queue.append(vehicle)
        return True

    def process_next_vehicle(self):
        if not self.is_operational or not self.is_open:
            return None
        if not self.vehicle_queue:
            return None
        return self.vehicle_queue.pop(0)

    def open_gate(self):
        if not self.is_operational:
            return False
        self.is_open = True
        return True

    def close_gate(self):
        self.is_open = False
        return True

    def get_queue_count(self):
        return len(self.vehicle_queue)

    def get_gate_info(self):
        return {"gate_id": self.gate_id,
                "gate_type": self.gate_type,
                "floor_number": self.floor_number,
                "is_operational": self.is_operational,
                "is_open": self.is_open,
                "queue_count": self.get_queue_count(),
                "queue_limit": self.queue_limit}