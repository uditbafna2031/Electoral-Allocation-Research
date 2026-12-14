# Electoral-Allocation-Research
> [!NOTE]
> **Status: Work in progress**: This repo is probably going to be updated for a few more weeks or months.

## Research question
How do different divisor-sequence structures (arithmetic, geometric, and power sequences $`d_n = n^p`$) change seat allocation and disproportionality under different vote distributions?

This project doesn't assume that one allocation formula is necessarily the best, it simply is comparing how different formulas behave.
## Already implemented:
- **Highest averages engine (`highest_averages`):** Supports D'Hondt (`dhondt`), Sainte-Laguë / Modified Sainte-Laguë (`saintelague`), and custom divisor functions d(n). Uses a min-heap (`heapq`) and exact fractions (`fractions.Fraction`) to avoid floating-point error
- **Largest-remainder methods (`largest_remainder`):** Hare and Droop quotas, with an optional bonus seat (simplified)
- **Electoral thresholds:** Applied prior to seat allocation (`threshold_percent`).
- **Disproportionality & structure metrics:** Gallagher index (`gallagher_index`), Loosemore-Hanby Index (`loosemore_hanby_index`), effective number of parties (`effective_number_of_parties`), and seat-to-vote advantage ratio (`Adv`)
- **Tie-breaking:** Higher vote total wins, falling back to input order.
## Quick usage

Run the built in comparison demo directly:

```bash
python3 saintelague.py
```

### Example output 
```text
=========== SAINTE-LAGUE Allocation Report (Threshold: 0.0%) ===========

6 parties are contesting for: 18 seats
Gallagher score: 3.3130
Loosemore hanby score: 5.5718
Effective parties: 1.97
Effective seats: 2.08
 Rank  | Party name         |   Vote % |   Seat % |      Seats |     Adv
--------------------------------------------------------------
 #1    | NPP                |   68.63% |   66.67% |        12 |   0.97x
 #2    | SJB                |   18.12% |   16.67% |         3 |   0.92x
 #3    | NDF                |    4.44% |    5.56% |         1 |   1.25x
 #4    | Other Parties      |    3.62% |    5.56% |         1 |   1.53x
 #5    | SLPP               |    3.04% |    5.56% |         1 |   1.83x
 #6    | SB                 |    2.15% |    0.00% |         0 |   0.00x
============================| Simulation done |============================
```

Or import individual allocation engines and metrics into your own scripts:

```python
from saintelague import saintelague, dhondt, highest_averages, gallagher_index

votes = {"Party A": 45000, "Party B": 32000, "Party C": 15000, "Party D": 8000}
seats = 10

# Standard methods with a 5% threshold
sl_seats = saintelague(votes, seats, threshold_percent=5.0)
dh_seats = dhondt(votes, seats, threshold_percent=5.0)

# Custom power-sequence divisor d_n = n^1.5
power_seats = highest_averages(votes, seats, divisors_fn=lambda n: n ** 1.5)

print("Sainte-Laguë:", sl_seats, "Gallagher:", gallagher_index(votes, sl_seats))
print("D'Hondt:     ", dh_seats, "Gallagher:", gallagher_index(votes, dh_seats))
```

## Files
- `saintelague.py` - Allocation engines, disproportionality metrics, report printing, and demo runner. Modular functions for the major parts.
- `test_allocation.py` - Tests with expected values calculated by hand (initially suggested with AI assistance).
## Running the tests

Requires Python 3 (standard library only, no external dependencies).

```bash
python3 test_allocation.py
```

## Planned
- [ ] More divisor families ($n^p$, geometric, shifted)
- [ ] Simulation framework with controlled vote distributions
- [ ] Historical election data (Sri Lanka and other cases)
- [ ] Modular code structure

## Notes
- A lower disproportionality score is not the same as "fairer".
- The "Hare + bonus" method (`bonus_seat=True`) is a simplified example, not a full reconstruction of Sri Lanka's or any other country's full district-level system.
- Example vote totals in `__main__` are preliminary test data and their exact source citation is not yet documented.
## AI assistance
AI tools (Claude, Gemini) were used for code review, debugging, and git/GitHub guidance. The research design, scenarios, and interpretation are mine.
mine.
