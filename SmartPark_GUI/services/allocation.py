import math
from abc import ABC, abstractmethod

class AllocationStrategy(ABC):
    def __init__(self, strategy_name):
        self.strategy_name = strategy_name

    @abstractmethod
    def select_space(self, vehicle, available_spaces):
        pass

class NearestSpotStrategy(AllocationStrategy):
    def __init__(self, entry_position=(0, 0)):
        super().__init__("Nearest Spot")
        self.entry_position = entry_position

    def select_space(self, vehicle, available_spaces):
        if not available_spaces:
            return None
        return min(available_spaces,
                   key=lambda space: math.dist((self.entry_position[0], self.entry_position[1]),
                                               (space.position[0], space.position[1])))

class NearestExitStrategy(AllocationStrategy):
    def __init__(self, exit_position=(0, 0)):
        super().__init__("Nearest Exit")
        self.exit_position = exit_position

    def select_space(self, vehicle, available_spaces):
        if not available_spaces:
            return None
        return min(available_spaces,
                   key=lambda space: math.dist((self.exit_position[0], self.exit_position[1]),
                                               (space.position[0], space.position[1])))