"""Reassign subjects to preserve all grouped logistic sufficient statistics."""
from pathlib import Path
import sys
import csv
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import ranges

if __name__=='__main__':
    ranges.root=here
    with (here/'intersections.csv').open('w', newline='') as f:
        out=csv.writer(f)
        out.writerow(['pool_target','pooled_count','lower','upper','cases_in_pair','result',
                      'cases_in_conditional_row_order'])
        for total in (9,23):
            ranges.enumerate_intersections(total,out)
