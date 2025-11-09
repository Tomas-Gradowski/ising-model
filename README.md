# Transverse Field Ising Model

Numerical study of the transverse field Ising model (TFIM) for n spin-½ particles.
The Hamiltonian is built and diagonalized using NumPy.

## Model
H = Σ σ_z,k σ_z,k+1 − Σ σ_x,k  
with σ_x = [[0,1],[1,0]] and σ_z = [[1,0],[0,−1]].

## Files
- `ising.py`: main script to build and diagonalize H.
- `report.pdf`: analytical derivation and results.

## How to Run
```bash
python3 ising.py

