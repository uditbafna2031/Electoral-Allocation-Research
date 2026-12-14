from saintelague import (dhondt, saintelague, largest_remainder,
                         highest_averages, gallagher_index,
                         loosemore_hanby_index)

VOTES = {"A": 100000, "B": 80000, "C": 30000, "D": 20000}
SEATS = 8

def test_dhondt():
    assert dhondt(VOTES, SEATS) == {"A": 4, "B": 3, "C": 1, "D": 0}

def test_sainte_lague():
    assert saintelague(VOTES, SEATS) == {"A": 3, "B": 3, "C": 1, "D": 1}

def test_hare():
    result = largest_remainder(VOTES, SEATS, 0.0, "hare")
    assert result == {"A": 3, "B": 3, "C": 1, "D": 1}

def test_droop():
    result = largest_remainder(VOTES, SEATS, 0.0, "droop")
    assert result == {"A": 4, "B": 3, "C": 1, "D": 0}

def test_scaled_divisors_are_equivalent():
    assert highest_averages(VOTES, SEATS, lambda n: 2 * n) == dhondt(VOTES, SEATS)

def test_tie_goes_to_bigger_party():
    result = highest_averages({"B": 50, "A": 100}, 2, lambda n: n)
    assert result == {"B": 0, "A": 2}

def test_bonus_needs_threshold():
    result = largest_remainder({"A": 30, "B": 30, "C": 40}, 5, 50.0, "hare", True)
    assert result == {"A": 0, "B": 0, "C": 0}

def test_total_seats_always_correct():
    for t in [0.0, 2.5, 5.0]:
        assert sum(dhondt(VOTES, SEATS, t).values()) == SEATS
        assert sum(saintelague(VOTES, SEATS, t).values()) == SEATS
        assert sum(largest_remainder(VOTES, SEATS, t).values()) == SEATS

def test_indices_dhondt():
    seats = dhondt(VOTES, SEATS)
    assert abs(gallagher_index(VOTES, seats) - 7.932) < 0.01
    assert abs(loosemore_hanby_index(VOTES, seats) - 9.239) < 0.01

if __name__ == "__main__":
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("passed:", t.__name__)
