# A tree proof of the two non-implications for Duet pair 713501167

Haobo Ma and Wenlin Zhang. Revision 1. CC BY 4.0.

The note gives a complete tree construction of a countably infinite model of
Duet pair 713501167. Both goals fail in that model. Perassi's public finite
implication theorems and the distinct finite-extension formalization with the
Claude assistants are cited at fixed revisions in the PDF.

Build the LaTeX with Tectonic 0.17.0:

    tectonic --untrusted note.tex

Alternatively run `pdflatex note.tex` twice. The source is self-contained;
there are no external figures or bibliography files.

Run the finite partial-diagram checks with ordinary Python 3.9 or later:

    python3 check.py

The six selected inputs are S = (0, 1, 2, 3, 8, 9). Consecutive even-odd
vertices are mates. Intermediate values may leave S. Each tree extension
retains three generations. The recorded diagram is partial: a frontier
direction awaits its companion in the next generation. It is not a finite
algebra.

The checks evaluate law A on all 216 triples from S and law B on all 36
pairs from S. They test both goals in every row indexed by S; at row 0 the
4704 values start with 150 and 278, and 12727 at x = y = 0 compares 1286
with 2. They exercise the two exceptional one-pair cases, the equal-label
case, the tree case, and the indirect inverse branch. On all 8,704 recorded
arrows the checks test the label swaps, injectivity, fixed-point freeness,
age conditions, the companion identity away from the frontier, and the
label inverse identity wherever defined. There are 1,232 frontier arrows.
The complete infinite argument is the written proof in note.tex.

The expected output is in checker-output.txt. Its SHA-256 is
810d1e006c673f5894ba8f224d792383e557b225d2606675fd41e8d461880c45.

Public Lean sources:

- [Finite implications](https://github.com/carlok/duet/blob/e2eeaabeb9a2abd74540ffd92fe1e8afb30dc0ca/lean/Settled/Finite713501167.lean):
  `Fin713501167.fin_L4704` and `Fin713501167.fin_L12727`, Perassi with the
  Claude Opus 5.5 assistant.
- [Finite-extension construction](https://github.com/carlok/duet/blob/e2eeaabeb9a2abd74540ffd92fe1e8afb30dc0ca/lean/Settled/Infinite713501167.lean):
  `M713501167.model`, `A_holds`, `B_holds`, `not_L4704`, and `not_L12727`,
  Perassi with the Claude Opus 5.6 assistant. The exported model statement
  covers the algebraic properties. The carrier built in its proof is a subtype of the
  natural numbers; the finite implications exclude a finite carrier. It uses at most
  four new pairs per extension, while this note proves the tree construction.

Copyright 2026 Haobo Ma and Wenlin Zhang.
https://creativecommons.org/licenses/by/4.0/
