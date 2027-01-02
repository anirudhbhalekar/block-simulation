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

Notes for later: 

We have to form a DS where we can 'inquire' a coordinate (x,y,z) and it will give us 
info about whether that stud is free (and on an active block) and what are the dimensions of the block that can 
be placed on that stud (ahead, to the right, and above). 

So we want a spatial hashmap? so we have O(1) access to a stud and its properties.

### 1 Jan 2027 

Made the necessary methods for a 'random configuration' sample (Builder class) but this is not truly random yet: 

- Need to say that adoining spaces are also 'available'. Ie (0,0) on the block can be floating if another part of the block is attached. 
- For simplicity maybe I will remove the block list and replace it with a block template and num block variable? 

### 1 Jan 2027 

Instead I just added a random anchor on the block to be placed, this allows more varied generation. I think this part is done.
Stability calculation for a construction is next. I also need to find a good way to do the searching. In my head I imagine a tree data structure, where we explore out from 1, 2, 3 blocks so on. Let's assume all the blocks are the same or there is an inherent order to the blocks list. 

For one block, there is one option. The second block then gets all the options that connect it to the HxW studs on the first (the formula in the notebook). For each one of these configurations, the third block can attempt to land on all the available studs on any of its own studs. We keep track of all available studs, but if we count each connection to the candidate block studs we risk repeat counting. Need to figure a way to circumvent this cleanly. 

Then so on and so forth. Essentially, we want to come with a method that takes a given construction, and a candidate block, and finds the number of ways that block can attach to that structure (not dipping below the ground plane). Then after this method is done, we need a tree structure we can traverse through to count up further. Could parallelize computation here to save on speed. I know the real number for 4 2x4 blocks is somewhere in the 100,000s so it wouldnt be terrible to compute sequentially but I would like to make this work for general dimensions and any number of. 

Also want to make a nicer way to visualise all of this. 

To find the ratio of stable v unstable constructions, I imagine MC will suffice here. For a few amount of blocks the answer could be confirmed but for something like 20 identical blocks I imagine there are quadrillions upon quadrillions of configurations. So MC could be a good way to explore a few properties: 

- Stable: Unstable ratio
- Average bounding box volume of a construction with specified blocks/dimensions

Also, some interesting questions for later: 

- Generate random stable/unstable structures. How would you do this, for an unstable structure an additional block could render it stable. So it is not neccessary that the partial structure is stable. This seems like a DP problem

- Is there ever a situation where you can have an N block stable structure and there is *no way* to add an N+1th block which will not make it unstable? 


### 2 Jan 2027 

Maybe we should not add a 'ground' plane as this is a bias that helps the number of stable constructions. If we just construct freely and calculate moments from the lowest level. Then again this could be unrealistic randomness? Maybe we should allow switching between the two modes. 

Now viz using pyvista, with one LEGO-style stud at the center of each unit grid cell. Could animate how to build such a construction (noting interferences, so each block should fly in such that it doesnt phase through existing blocks).

For stability, the vertical projection of the center of mass must fall inside the convex hull of the lowest blocks' ground-contact footprints; a bounding rectangle can incorrectly include unsupported areas.

TODO: 

- ~~Stability calc (moment calculator in ZX and ZY plane)~~
- Searcher class (build a tree to explore each config for N blocks)
- Animate construction

Another key observation: we assume infinite sticking force, in reality a moment high enough can rip a block or sub-structure out of its studs. How could we calculate this? And should this be part of the stability calc. In this way there is a spectrum of stable constructions - one one end, zero sticking power (frictionless blocks placed on each other, so each block has to balance on the one its placed and none can be attached below another), and another has infinite sticking power (which if we assume there is a ground plane with studs that means each structure is stable so long as its connected.). So far I was assuming the blocks connect with infinite sticking power to each other, but the ground plane is a frictionless surface

MC experiments: 

- Expected behaviour with a ground plane. One block is stable all the time, then increasing the number of blocks will reduce number of stable constructions but in the limit it should creep back to 1.0 as lower levels are increasingly biased with growing number of blocks (more availability). 
- Without a ground plane, it is very unlikely to have COM within the convex hull of the foundation. Im sure this can be proven, but it makes intuitive sense. 

Observations: 
- Random search is fast enough but this can certainly benefit from GPU parallelization. I imagine this will be necessary for the searching class. Question is whether I do this in C++ or use something like JAX/PyTorch here. 
  

### 3 Jan 2027
