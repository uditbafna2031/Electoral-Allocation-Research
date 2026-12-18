"""Scenario 2: two big parties (46% share each), 2 small parties (4% share each).

Here, we compare D'Hondt, n^2, and geometric (r = 2) on both indices.
Also prints the predicted long-run limits:
  - n^2:       Gallagher of seat shares proportional to votes^(1/2)
  - geometric: Gallagher of equal seat shares (the ceiling)

The import file here is called allocation so I'm importing from there, if the file name or function names are different, change them for the exact same results I'll get.
"""

import saintelague

scenario = {"A": 4600, "B": 4600, "C": 400, "D": 400}

methods = {
    "D'Hondt": lambda n: n,
    "n^2": lambda n: n**2,
    "geometric r=2": lambda n: 2 ** (n - 1),
}

print("seats | method | seats won | Gallagher | Loosemore-Hanby")
for seats in [18, 100, 1000]:
    for name, fn in methods.items():
        won = saintelague.highest_averages(scenario, seats, fn)
        g = round(saintelague.gallagher_index(scenario, won), 2)
        lh = round(saintelague.loosemore_hanby_index(scenario, won), 2)
        print(seats, name, won, g, lh)

print()
print(
    "Predicted long-run Gallagher for n^2 (expect about 10.45):",
    round(
        saintelague.gallagher_index(scenario, {k: v**0.5 for k, v in scenario.items()}),
        2,
    ),
)
print(
    "Predicted long-run Gallagher for geometric, equal shares (expect about 29.70):",
    round(saintelague.gallagher_index(scenario, {k: 1 for k in scenario}), 2),
)
# Output: 
# seats | method | seats won | Gallagher | Loosemore-Hanby
# 18 D'Hondt {'A': 9, 'B': 9, 'C': 0, 'D': 0} 5.66 8.0
# 18 n^2 {'A': 7, 'B': 7, 'C': 2, 'D': 2} 10.06 14.22
# 18 geometric r=2 {'A': 6, 'B': 6, 'C': 3, 'D': 3} 17.91 25.33
# 100 D'Hondt {'A': 46, 'B': 46, 'C': 4, 'D': 4} 0.0 0.0
# 100 n^2 {'A': 39, 'B': 39, 'C': 11, 'D': 11} 9.9 14.0
# 100 geometric r=2 {'A': 27, 'B': 27, 'C': 23, 'D': 23} 26.87 38.0
# 1000 D'Hondt {'A': 460, 'B': 460, 'C': 40, 'D': 40} 0.0 0.0
# 1000 n^2 {'A': 386, 'B': 386, 'C': 114, 'D': 114} 10.47 14.8
# 1000 geometric r=2 {'A': 252, 'B': 252, 'C': 248, 'D': 248} 29.42 41.6

# Predicted long-run Gallagher for n^2 (expect about 10.45): 10.45
# Predicted long-run Gallagher for geometric, equal shares (expect about 29.70): 29.7
