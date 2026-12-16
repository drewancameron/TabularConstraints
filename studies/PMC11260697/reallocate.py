"""Vary travel and distance among the early presenters."""
import sys
from pathlib import Path
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parents[1]/'batch'))
import range as realloc
realloc.QUESTIONS[folder.name]=[('controls','travel','ge60','distance','ge10')]
realloc.run(folder.name)
