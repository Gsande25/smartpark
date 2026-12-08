from models import Car, ParkingSpace
from services import NearestExitStrategy, NearestSpotStrategy

def test_nearest_spot_strategy():
    car = Car("V1", "C-101", 4.0, 2.0)
    far_spot = ParkingSpace("F2-A", 12.0, floor_number=2, space_type="car", position=(10, 10))
    near_spot = ParkingSpace("F1-A", 12.0, floor_number=1, space_type="car", position=(1, 2))

    strategy = NearestSpotStrategy(entry_position=(0, 0))
    selected = strategy.select_space(car, [far_spot, near_spot])

    assert selected is near_spot
    assert strategy.select_space(car, []) is None

def test_nearest_exit_strategy():
    car = Car("V1", "C-101", 4.0, 2.0)
    spot_near_entry = ParkingSpace("F1-A", 12.0, floor_number=1, space_type="car", position=(0, 0))
    spot_near_exit = ParkingSpace("F1-B", 12.0, floor_number=1, space_type="car", position=(20, 20))

    strategy = NearestExitStrategy(exit_position=(20, 21))
    selected = strategy.select_space(car, [spot_near_entry, spot_near_exit])

    assert selected is spot_near_exit