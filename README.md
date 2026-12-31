## Block Configuration Simulation

I was gifted 4 2x4 rubber 'Lego' blocks (stress toys of sorts) on a business course I took at the request of the company presently employing me (Dec 2026). 

Me and a colleague got to talking about all the different ways to attach all 4 blocks together. Out of all these configs, how many of them are stable? How can I find the stable/unstable ratio for an arbitrary number and dimension set of blocks. E.g. say you have a bucket of Lego bricks of arbitrary rectangular dimensions (we can extend this to non-rectangular dimensions and just a general 'cartesian grid shape thing'). How many unique builds can I make from this and how many of those builds can stand firm on the ground (of course not counting 'illegal' building techniques as by that).

We pondered on the simple case (2 2x4 blocks) and were able to find the exact number but a general algorithm for 3 seemed to stump us as it we weren't able to find a clean way to represent each possible configuration. 

This journal will serve as my attempt at solving the problem. I will try and minimise AI use except for basic coding tasks / autocomplete as I would like to explore my problem solving ability. I have not yet googled an answer, so this remains a bit of an isolated experiment. It is completely plausible that the answer is more trivial than I think and even analytical. No matter. 


## Log

### 25 Dec 2026

Worked on the simplest problem: 2 blocks of dimension $H \times W$

### 28 Dec 2026

Partially finished working on a class to store blocks and placements. Logic in place to count all sorts of iterations, but not finished the connectivity logic (i.e ensuring each set of blocks is effectively connected in the lego fashion) this would require some sort of graph DS. 

### 30 Dec 2026

Made builder and construction data classes. Trying to figure a way to optimize the search (naive search with 4 blocks took too long)

### 31 Dec 2026