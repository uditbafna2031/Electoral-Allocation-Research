# Math Foundations:

## Table of contents:
1. Why $`\text{seat share}_i = V_i^{1/p} / \sum_j V_j^{1/p}`$
2. --Coming Soon--

---

> ### Chapter 1: Why $`\text{seat share}_i = V_i^{1/p} / \sum_j V_j^{1/p}`$

> [!NOTE]
> Here I'm actually just going to explain why $`\text{seats}_i \propto V_i^{1/p}`$.
> This is approximately true in the long run, with many seats. With fewer seats, rounding matters.
> This argument is informal and should not be taken as a proof.

Just so you know: $`V_i`$ = votes for party $`i`$, $`p`$ = the exponent in the divisor, $`n`$ = a party's own seat number, $`c`$ = the cutoff, $`j`$ runs over all parties.

To start, since $`x^{1/y} = \sqrt[y]{x}`$, all we are really finding here is: "Why is $`\text{seats}_i \propto \sqrt[p]{V_i}`$?"

The rule is really answering this question: *"If every party uses its votes (which are never used up) to bid on seats and the highest bidder wins each seat, how many seats can a party buy before its bid drops too low?"*

To answer that, we can look at a specific case, say $`p = 2`$:

* **1st seat:** $`1^2 = 1`$
* **2nd seat:** $`2^2 = 4`$
* **3rd seat:** $`3^2 = 9`$
* **4th seat:** $`4^2 = 16`$

This tells us that for a party's $`n`$-th seat, $`\text{price} = n^p`$ (here $`p = 2`$).

A party's bid for its $`n`$-th seat is its votes divided by that seat's price, $`V \div n^p`$.

A party wins its $`n`$-th seat while its bid, $`V \div n^p`$, is at least the cutoff $`c`$ (the lowest winning bid, the same for every party). So its last seat satisfies $`n^p \approx V/c`$, which gives $`n \approx (V/c)^{1/p}`$. Since $`c`$ is the same for all parties, $`\text{seats}_i \propto V_i^{1/p}`$.

Example ($`p = 2`$): a party with $`4\times`$ the votes gets only $`\sqrt{4} = 2\times`$ the seats.

If we reverse the question and start from the votes, the number of seats is proportional to the $`p`$-th root of the votes.

Dividing by $`\sum_j V_j^{1/p}`$ just rescales the seat counts so the shares add up to 100% (in the long run).
