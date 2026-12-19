Finite posets with one clique polynomial and Teimoori Faal's root order question
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 by running tectonic note.tex or run pdflatex note.tex twice.
All references are in note.tex.

Run python3 check.py with Python 3.9 or later and assertions enabled.
For Theorem 4 the script counts cliques by enumerating subsets of 34
representatives on 6, 8, 10 and 12 vertices. It searches for maps fixing
the mark on all 1156 ordered pairs, including pairs of different orders.
For Theorem 1 it checks the degrees, sizes and absence of triangles on
62 graphs for 1 through 5 branches. It tests 1364 ordered pairs within
these sizes. A path can end at any vertex reached in exactly d steps,
and its attached cycle can map to any closed walk of length g there.
Different branches share just the root, so they can be tested separately.
All counts and adjacency tests are exact. The general proofs are in the note.
