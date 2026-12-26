# Compressed Zero-Divisor Graphs of Finite Rings

Coursework in abstract algebra, Altai State University, 2026.  
Supervisor: A. S. Monastyreva.

## Problem
Study the compressed zero-divisor graph Γ~(R) of finite rings — specifically the ring of integers modulo n (Z_n) and Gaussian integers modulo n (Z_n[i]) — following the construction of Zhuravlev & Monastyreva (2020). Reproduce the core structural properties of the classical zero-divisor graph and apply the Sinha–Kaur (2022) description of the zero-divisor graph of Z_{2^n}[i].

## What I did
- Reviewed the literature: Beck (1988), Anderson–Livingston (1999), Redmond (2002), Zhuravlev–Monastyreva (2020), Sinha–Kaur (2022).
- Worked through the theory of zero-divisor layers for n = 2^m.
- Wrote Python code to construct the zero-divisor graph of Z_{2^n}[i].
- Visualized the graphs for n = 2, 3, 4:

| n | Vertices | Edges | Figure |
|---|----------|-------|--------|
| 2 | 7   | 10  | `graph_n2.png` |
| 3 | 31  | 68  | `graph_n3.png` |
| 4 | 127 | 392 | `graph_n4.png` |

## Files
- `odzhile.py` — Python implementation (NetworkX + Matplotlib)
- `graph_n2.png`, `graph_n3.png`, `graph_n4.png` — generated graphs
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
python odzhile.py
```
### Graphs
https://graph_n2.png/
https://graph_n3.png/
https://graph_n4.png/
