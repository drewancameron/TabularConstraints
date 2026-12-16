"""Vary the number with comorbidity and physical activity among cases."""
import sys
from pathlib import Path
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parents[1]/'batch'))
import range as realloc
realloc.QUESTIONS[folder.name]=[('cases','comorbidity','yes','active','yes')]
realloc.run(folder.name)
