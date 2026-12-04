## written answers

## part 1
# Why do we break reads into k-mers instead of just trying to find overlaps between the full-length reads directly?    Hint: think about computational cost with millions of reads.
Breaking this into kmers helps the computer find a set limit of iterations and trials to allign rather than massive trail and error sets with millions of reads which would be computationally heavy. The kmer distinction sets the number of nodes to a fixed number which helps limit the computation to a feasible amount

## part 2
#  Look at your printed graph. How many nodes have exactly one outgoing edge and one incoming edge? What does that tell you about the structure of this particular dataset (i.e., is there a unique, unambiguous path through it)? Why do the edges not all have the same weight?
There are 11 nodes that have 1 outgoing and 1 incoming edge. There are 2 nodes that don't. This means that there is a unique and linear (Eulerian) progression through this dataset. They don't have the same weights because the reads either overlap by one, two, or three bases between lines leading to the same prefix catching the same suffix multiple times

## part 3
# Run your function and print the reconstructed sequence. Does it match a sequence you could have guessed by eye from the original reads?
ATGGCGTGCACGTATG
Yes!

## part 4
# Find a valid sequence that could be represented by this graph. Is it the only one? Why or why not? 
CAATTCGGATCTTTCGGAATTGG
No. The repeat sections allow for multiple rounds around portions of the sequence such as CAATTCGGATCTTTCGGATCTTTCGGAATTGG

# If you were an assembler developer, name one way you could reduce this ambiguity (e.g., something about read length, k-mer size, or paired-end information — one sentence of informed speculation is fine).
The shorter k-mers will have more overlap due to the nature of less possible combinations. So making the k-mers larger would help clear this up especially if they are large enough to span the repeat segments. Increasing the read length to accomadate more of the repeat region would also help identify how many cycles around would accurately map to the real genome.

