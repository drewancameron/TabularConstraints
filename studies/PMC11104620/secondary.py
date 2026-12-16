"""Adjusted-only sensitivity using the printed cells in Table 5."""
from pathlib import Path
import sys
import numpy as np

folder = Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent/'PMC11220119'))
from search import Problem
for seed in range(83,89):
    p = Problem(folder.name, seed)
    # Every displayed adjusted component has two places and is at least 0.40.
    # Thus uniform 0.02 equals the planned wider band on these targets.
    assert p.small and np.min(p.target)>=.4
    p.run(seed,2000,f'candidate_{seed}.csv')
