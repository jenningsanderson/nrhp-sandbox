#!/usr/bin/env python3
"""Walpole Academy (75000230), Main St., Walpole.
Evidence read/viewed: 1831 Greek Revival 3-bay prostyle temple, Doric portico, pediment semicircular louvered fan, triglyph entablature, octagonal arcaded cupola square base+semicircular dome, flushboard facade/clapboard sides, 6/6 sash shutters, fan over paneled door, later rear extension. Photo viewed front-on.
MATCH: REASSIGNED confident identity: rejected top 51064475 unnamed irregular 307m2 dist20m and 47704857 Bridge Memorial Library; chosen 8e91ee1b named 'Walpole Historical Society' 288.6m2 dist91.8m — nomination: academy acquired by Walpole Historical Society 1950 as museum, rectangular 24x12.4m temple plan. NRHP point offset.
Frame: u at -9deg from east; explicit dims in massing/openings/refine.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import math, sys
from pathlib import Path
REF="75000230"; NAME="Walpole Academy"; GERS="8e91ee1b-b670-440d-ba3e-903e410fcb9c"
ANG=-9; EAVE=7.5; TOTAL=14.5
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.42474935, 43.07807195)
FOOTPRINTS=[{'gersId': '8e91ee1b-b670-440d-ba3e-903e410fcb9c', 'version': 4, 'outline': [[-72.4248832, 43.0781428], [-72.4249062, 43.0780338], [-72.4246155, 43.0780011], [-72.4245925, 43.0781101], [-72.4248832, 43.0781428]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ab274e49311b52c07d355195008a45408737c6a9311b52c0c67df502fd894540fb777de62c1b52c0a9c6a6f0fb8945401f6805862c1b52c0607e0283ff894540ab274e49311b52c07d355195008a4540",-72.42474935,43.07807195)
T,_th=uv_transform(ANG)

def massing(s):
 s.walls(-9.0,4.0,-6.2,6.2,0,EAVE); s.roof_gable(-12.0,4.0,-6.2,6.2,EAVE,10.6,axis="u",over=0.35)
 s.walls(4.0,12.0,-4.0,4.0,0,5.2); s.roof_gable(4.0,12.0,-4.0,4.0,5.2,7.2,axis="u",over=0.25)
def openings(s):
 F=((-9.0,-6.2),(-9.0,6.2)); S=((-9.0,-6.2),(4.0,-6.2)); N=((4.0,6.2),(-9.0,6.2))
 for t in (0.18,0.82): s.win(F,t,1.25,1.1,3.4); s.win(F,t,1.25,4.6,6.9)
 s.win(F,0.5,1.35,0.15,3.3,'door'); s.win(F,0.5,1.25,4.6,6.9)
 s.win(((-12.0,-6.2),(-12.0,6.2)),0.5,3.2,8.2,9.7,'arch')
 for t in (0.22,0.5,0.78):
  s.win(S,t,1.05,1.1,3.3); s.win(S,t,1.05,4.6,6.8); s.win(N,t,1.05,1.1,3.3); s.win(N,t,1.05,4.6,6.8)
 for t in (0.3,0.7): s.win(((4.0,-4.0),(12.0,-4.0)),t,0.95,1.2,3.2); s.win(((12.0,4.0),(4.0,4.0)),t,0.95,1.2,3.2)
def refine(s):
 for v in (-5.6,-1.9,1.9,5.6): s.column(-11.55,v,0.15,7.5,0.34)
 s.box(-12.0,-8.9,-6.2,6.2,7.15,7.65,mat='trim')
 s.box(-4.2,-0.8,-1.9,1.9,9.9,11.0,mat='wall'); s.cyl(-2.5,0,1.65,11.0,12.9,mat='trim',seg=8)
 s.cone(-2.5,0,1.95,12.9,TOTAL,mat='roof',seg=8)
 s.steps(((-12.0,-6.2),(-12.0,6.2)),0.5,w=2.2,top=0.35,n=2)

def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 14.5m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
