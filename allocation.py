import heapq
from fractions import Fraction
from itertools import product

def highest_averages(votes_dict, seats, divisors_fn, threshold_percentage=0.0):
    min_votes = sum(votes_dict.values()) * (Fraction(str(threshold_percentage))/100) # (Fraction(str(threshold_percentage))/100) -> make into percentage
                                                                                     # sum(votes_dict.values) -> add every single vote to the elction
                                                                                     # multiplying both together gives us the minimumn votes a party needs.
    score = {party: 0 for party in votes_dict}
    start_div = Fraction(str(divisors_fn(1))) # Calculate the starting divisor 
    heap = [
        (start_div / votes, -votes ,i , party, votes) # We divide divisor by votes to that in a min heap, more votes means lower number which means higher place in heap.
                                              # Everything else is just for tie breaking and info, for example -votes
                                              # A bigger party has a smaller negative number, which is good for tie breaking in a min-heap.
        for i, (party,votes) in enumerate(votes_dict.items()) # Loops through every party and gives it an index i (0, 1, 2...) to break exact ties.
        if votes > 0 and votes >= min_votes # Filters out parties that got zero votes or failed the threshold before they even enter the heap.
    ]
    heapq.heapify(heap)
    if not heap: #if heap is empty
        return score
    for _ in range(seats):
        _, neg_votes, idx, winning_party, orginal_votes = heap[0]
        score[winning_party] += 1
        next_heap_key = Fraction(str(divisors_fn(score[winning_party] + 1))) / orginal_votes # Just divides the next divisor of the winning party with their original votes
        heapq.heapreplace(heap, (next_heap_key, neg_votes, idx, winning_party, orginal_votes)) # Divides the bigger divisor by the party's total votes.
                                                                                                    # Replaces the old entry at the top of heap with this new larger number
                                                                                                    # Re-sorts the queue so we can get the next party to do this to.
    return score
def saintelague(votes_dict, seats, threshold_percent=0.0, first_divisor=1.0): # Made this and any other configuration of this into a tiny combination now
    return highest_averages(
        votes_dict, seats,
        lambda n: first_divisor if n == 1 else 2 * n - 1, 
        threshold_percent
    )
def dhondt(votes_dict, seats, threshold_percent=0.0):
    return highest_averages(votes_dict, seats, lambda n: n, threshold_percent)
def largest_remainder(votes_dict, seats, threshold_percent=0.0, quota_type="hare", bonus_seat=False):
    score = {party: 0 for party in votes_dict} # Every party has a score of 0 at the start
    total_votes = sum(votes_dict.values())
    if seats <= 0 or total_votes == 0: # If there are not seats or no votes, just return the score
        return score
    remaining_seats = seats # Remaing seats is borrowing from seats, not the other way around, don't change that pls.
    min_votes = total_votes * (Fraction(str(threshold_percent)) / 100) # Minimumn votes you need to pass
    qualifying = {p: v for p, v in votes_dict.items() if v > 0 and v >= min_votes} # Asks if votes are more than 0 and more than minimumn votes.
    if not qualifying:
        return score
    if bonus_seat:
        top_party = max(qualifying, key=qualifying.get) # Key just tells max how to look at it. Instead of alphabetically, it looks at it from the votes instead.
                                                        # It returns the winning party's name rather than the raw vote number.
        score[top_party] += 1
        remaining_seats -= 1
    qualifying_votes = sum(qualifying.values()) # Gives us the total votes of the parties that did make it through
    if remaining_seats <= 0:
        return score
    if quota_type == "droop":
        quota = Fraction(qualifying_votes // (remaining_seats+1) + 1) # Droop quota is basically the smallest number of wins that gurantees you a seat
                                                                  # This is so that big parties can just snag seats quickly instead of leaving seats in remainder rounds
    else:
        quota = Fraction(qualifying_votes, remaining_seats) # Hare quota is for maximum fairness
    remainders = []
    seats_allocated = 0
    for i, (party, votes) in enumerate(qualifying.items()):
        exact_seats = Fraction(votes, 1)/quota # Did fraction(votes,1) to stop python from approximating the float...
                                               # By the way, it calculates the seats the party can take
        whole_seats = int(exact_seats) # Floor it to see guranteed seats
        score[party] += whole_seats # Give the party those 3 guranteed seats
        seats_allocated += whole_seats # And also update how many seats are allocated
        remainders.append((exact_seats - whole_seats, votes, -i, party)) # Appends a tuple to find seats left over (exact_seats - whole_seats)
                                                                   # Appending votes is for if there's a tie
                                                                   # Party is so that they can compete for any leftoveer seats in the next step
    remainders.sort(reverse=True) # Sorts it from biggest leftover fraction to the smallest
    for _, _, _, party in remainders[: remaining_seats-seats_allocated]: # The remainders[: remaining_seats - seats_allocated] sees how many tickets 
                                                                          # are still left and slices it the list to only show the parties that is closest to affording one.
        score[party] += 1
    return score
def loosemore_hanby_index(votes_dict, seats_won):
    total_votes = sum(votes_dict.values())
    total_seats = sum(seats_won.values())
    if total_votes == 0 or total_seats == 0: # If there are literally no votes or seats in the simulation
        return 0.0
    votes_scale = 100/total_votes # By the way, you probably saw this scale thing reccurring in my code
                                  # It's just a way to turn raw votes into percentages quicker... 
    seats_scale = 100/total_seats # Same here
    total_diff = sum(
        abs((seats_won.get(p, 0) * seats_scale) - (votes_dict[p] * votes_scale)) # Get the seats won in percentage of each party
                                                                                 # Get the votes in percentage of each party
                                                                                 # Subtract both from each other to see the gap between them
        for p in votes_dict 
    )
    return total_diff/2 # We divide by two as every seat stolen from the party is the exact same seat given to another
                        # So to stop it from giving us double results we divide by two
def effective_number_of_parties(counts_dict):
    total = sum(counts_dict.values())
    if total == 0:
        return 0.0
    return 1.0 / sum((count / total) ** 2 for count in counts_dict.values() if count > 0) # Lets examine this from the inside out:
                                                                                          # Count/total lets us know each party's share of the votes as a decimal
                                                                                          # Squaring that lets big parties get bigger and small parties get smaller
                                                                                          # After that we add the shared squares together 
                                                                                          # Then divide it by 1 to get the answer of the question: how many x% blocks make up a full 100% parliament?
def gallagher_index(votes, seats_won):
    
    total_votes = sum(votes.values())
    total_seats = sum(seats_won.values())
    
    if total_votes == 0 or total_seats == 0:
        return 0.0

    vote_scale = 100/total_votes
    seat_scale = 100/total_seats
    sum_of_squares = sum(
        ((seats_won.get(party, 0) * seat_scale) - (votes[party] * vote_scale)) ** 2 # (seats_won.get(party, 0) * seat_scale): This calculates the seat percentage. 
                                                                                    # Because division is slow, we multiply by our pre-calculated seat_scale 
                                                                                    # (which equals 100 / total_seats). We also use .get(..., 0) 
                                                                                    # so it safely handles any 0-seat parties without crashing. 
                                                                                    # (votes[party] * vote_scale): This calculates the vote percentage using the 
                                                                                    # pre-calculated vote_scale (100 / total_votes).

        for party in votes #looks at one vote in the dictionary at a time
    )
    return (sum_of_squares / 2) ** 0.5
def print_function(method_name, votes_dict, seats_won, total_seats, threshold_percent):
    total_votes = sum(votes_dict.values())
    lh_score = loosemore_hanby_index(votes_dict, seats_won)
    gallagher_score = gallagher_index(votes_dict, seats_won)
    enp_votes = effective_number_of_parties(votes_dict)
    enp_seats = effective_number_of_parties(seats_won)
    sorted_parties = sorted(
        seats_won.items(), 
        key=lambda x: (x[1], votes_dict.get(x[0], 0)),
        reverse=True
    )

    # Color definitions
    CYAN  = "\033[1;96m"  # Allocation method
    BLUE  = "\033[1;94m"  # Column headers
    RESET = "\033[0m"

    print(f"\n=========== {CYAN}{method_name}{RESET} Allocation Report (Threshold: {threshold_percent:.1f}%) ===========\n")
    print(f"{len(votes_dict)} parties are contesting for: {total_seats} seats")
    print(f"Gallagher score: {gallagher_score:.4f}{RESET}")
    print(f"Loosemore hanby score: {lh_score:.4f}")
    print(f"Effective parties: {enp_votes:.2f}")
    print(f"Effective seats: {enp_seats:.2f}")
    print(f"{BLUE} {'Rank':<5} | {'Party name':<18} | {'Vote %':>8} | {'Seat %':>8} | {'Seats':>10}{RESET} | {'Adv':>7}")
    print("-" * 62)

    for rank, (party, seats) in enumerate(sorted_parties[:10], 1):
        vote_pct = (votes_dict.get(party, 0) / total_votes * 100) if total_votes > 0 else 0.0
        seat_pct = (seats / total_seats * 100) if total_seats > 0 else 0.0
        adv_ratio = seat_pct/vote_pct if vote_pct > 0 else 0.0
        print(f" #{rank:<4} | {str(party):<18} | {vote_pct:>7.2f}% | {seat_pct:>7.2f}% |{seats:>10,} | {adv_ratio:>6.2f}x")

    print("============================| Simulation done |============================")
    

if __name__ == "__main__":
    votes_dict = dict(zip(
            ["NPP", "SJB", "NDF", "SLPP", "SB", "Other Parties"],
            [788636, 208249, 51020, 34880, 24746, 41594]
        ))

    seat_scenarios = [18]
    thresholds = [0.0, 2.5, 5.0]
    methods = [
        ("SAINTE-LAGUE", saintelague, {}),
        ("D'HONDT", dhondt, {}),
        ("LARGEST REMAINDER (HARE)", largest_remainder, {"quota_type": "hare"}),
        ("HARE + BONUS (SIMPLIFIED)", largest_remainder, {"quota_type": "hare", "bonus_seat": True})
        ]

    for seats, thresh, (name, func, kwargs) in product(seat_scenarios, thresholds, methods): # Product(seat_scenarios, thresholds, methods) just 
                                                                                             # Pairs every item in seat_scenarios with every item in thresholds and every item in methods
                                                                                             # Seats gets the seat count while thresh gets the threshold
                                                                                             # The name, func, kwargs thing just splits the method into 3 parts: 
                                                                                             # The display name ("SAINTE-LAGUE"), 
                                                                                             # The actual function (saintelague), 
                                                                                             # And any extra settings ({})
        seats_won = func(votes_dict, seats, thresh, **kwargs)
        print_function(name, votes_dict, seats_won, seats, thresh)
    
