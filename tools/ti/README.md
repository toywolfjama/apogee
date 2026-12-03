# TI-84 Plus CE programs

Source for the calculator programs in `/downloads`.

- `p1.py` builds P1MOTION (Unit 1), `p2.py` builds P2FORCE (Unit 2), `build_ti.py` builds PHYSNOTE (Unit 3; run `add_work.py` first).
- `p3.py` builds P3ENERGY (Unit 3 energy and momentum, replaces PHYSNOTE) and `p4.py` builds P4CIRCLE (Unit 4 circular motion and gravity); `test_p3.py` and `test_p4.py` check every solver.
- All programs default to g = 9.8 and show numbers through Y₀ (3 decimals between 0.1 and a million, otherwise 4 significant figures in scientific notation). Solvers can take a `guard` so impossible inputs show a message instead of ERR:DIVIDE BY 0.
- `m3c.py` builds M3CTRIG (Math 3C Unit 4) and M3CFINAL (Math 3C cumulative); `test_m3c.py` runs every solver with known answers.
- `tilib.py` has the shared pieces: guided solvers, the work-and-answer screen, notes slides, and build checks (labels, menus, line lengths, token audit).
- `tisim.py` is a small TI-BASIC interpreter used by `test_p1.py` and `test_p2.py` to run every solver with known answers.

Requires `pip install tivars`.
