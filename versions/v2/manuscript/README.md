# The minimum rectangular size in Su and Hu’s negative-association problem

Build `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`), or run `pdflatex note.tex` twice. The bibliography and weight table are included in the source.

Run `python3 check_table.py` with Python 3.9 or newer. The script reads the weight table in `note.tex` and computes the conditional upper-set slacks and the indicator covariance for that table and its 79-atom corner-deleted variant using integer arithmetic. `table-check.txt` lists the counts and exact values.

The Lean declarations linked in the note establish the lower bound, the three-bit upper-set bound, and attainment for Su and Hu’s original table (arXiv:2609.23313v1, Table 4.1). The witness-shape restrictions and the corner deletion are written proofs.
