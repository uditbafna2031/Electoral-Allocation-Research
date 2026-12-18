# AI-use log

### Plain record of which AI tool helped with what. Adding an entry _after_ each working session.

## Day 1 ([Dec 15])
**Claude**: Reviewed my code for apportionment. Identified issues like droop quota, divisors, tie-breaks, bonus seats, thresholds, and tidying. Advised on initial test cases (Claude calculated by hand the expected outputs, which I haven't yet independently checked.

**Gemini**: Helped with Git operations and preparing documentation. I implemented the solutions, carried out the tests and committed the code to the Git repo.

## Day 2 ([Dec 16])
**Claude**: Suggested that for divisors of the form $n^p$, long-term seat distributions are proportional to votes raised to the 1/pth power (i.e square root for p = 2). Offered suggestions for experiments to validate this (including a geometric experiment).

I ran experiments to test this. For my 10,000 seat case, the observed outcomes agreed with the expected limiting values (for my test data). I analysed and worked through Claude's explanation until I understood why this was so. One of my expectations (that the geometric approach would be more fair than using $n^2$) turned out to be incorrect. I independently noted this.

## Day 3 ([Dec 18])

Claude looked at my Chapter 1 notes (in math_foundations.md) and recommended changes. We both iterated on two further vote distributions (two large & two small; and a near equal 3 part contest). Worked out by hand what the expected limiting values should be for these.

I re-drafted chapter 1 (in my own words). Before carrying out each experiment, I prepared my own expected outcomes. Then I performed both sets of experiments. Finally I compared observed outcomes with my expectations.

My description of the $\text{votes}^{1/p}$ rule can be found in math_foundations.md
