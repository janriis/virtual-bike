import sys, os
_w=os.path.dirname(os.path.abspath(__file__)); _k=os.path.dirname(_w); sys.path.insert(0,_k); os.chdir(_k)
from geo import *
squares=[(e['tags']['name'],rings(e)[0]) for e in load() if e.get('tags',{}).get('place')=='square' and e['type']=='way']
os.chdir(_w)
