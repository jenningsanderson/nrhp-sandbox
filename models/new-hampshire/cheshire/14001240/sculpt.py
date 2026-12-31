#!/usr/bin/env python3
"""Hutchinson House (14001240), 400 Alstead Center Rd., Alstead.
Evidence read/viewed: 1805-09 Georgian/Federal 2-story white clapboard, east 5-bay facade center 10-panel door, 12/12 sash with blinds, low hip roof, two brick chimneys, south 3+door/4, north 3/3, 1998 1-story kitchen ell at NW + 24ft garage west (garage outside footprint). Photos in Text PDF pp.41-42 viewed; Photos PDF not digitized.
MATCH: ASSUMPTIVE identity_held: a1639728 180.3m2 dist34.9m score5.1, only candidate within 192m, E-W rectangle matching main+ell west of east facade/road; no name/address in footprint. Rejected distant candidates >192m.
Frame: u at 0deg from east; explicit dims in massing/openings/refine.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import math, sys
from pathlib import Path
REF="14001240"; NAME="Hutchinson House"; GERS="a1639728-c33d-43a8-a8db-6191eaed2b94"
ANG=0; EAVE=6.3; TOTAL=8.1
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.35, 0.22, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.32789762499999, 43.122348175)
FOOTPRINTS=[{'gersId': 'a1639728-c33d-43a8-a8db-6191eaed2b94', 'version': 4, 'outline': [[-72.3280101, 43.1223043], [-72.3277876, 43.122301], [-72.3277851, 43.1223921], [-72.3280077, 43.1223953], [-72.3280101, 43.1223043]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007e10131efe1452c08154d4aaa78f45403282d778fa1452c051a2258fa78f45406e275b6efa1452c0f664598baa8f454084150214fe1452c0915731a6aa8f45407e10131efe1452c08154d4aaa78f4540",-72.32789762499999,43.122348175)
T,_th=uv_transform(ANG)

def massing(s):
 # Stage 5: identity still unproven (34.9m/score5.1, noted); geometry fix --
 # garage-with-workshop-above at west (taller), kitchen ell 1-story between.
 s.walls(-0.5,9.0,-5.0,5.0,0,EAVE); s.roof_hip(-0.5,9.0,-5.0,5.0,EAVE,TOTAL,3.0,over=0.35)
 s.walls(-4.5,-0.5,0.0,5.0,0,3.4); s.roof_gable(-4.5,-0.5,0.0,5.0,3.4,4.7,axis="u",over=0.25)
 s.walls(-9.0,-4.5,-0.5,5.0,0,5.2); s.roof_gable(-9.0,-4.5,-0.5,5.0,5.2,6.9,axis="v",over=0.25)
def openings(s):
 F=((9.0,-5.0),(9.0,5.0)); S=((9.0,-5.0),(-0.5,-5.0)); N=((-0.5,5.0),(9.0,5.0))
 for t in (0.12,0.32,0.68,0.88): s.win(F,t,0.95,1.0,2.9); s.win(F,t,0.95,3.9,5.8)
 s.win(F,0.5,1.15,0.15,2.75,'door'); s.win(F,0.5,0.95,3.9,5.8)
 for t in (0.2,0.45,0.7,0.9): s.win(S,t,0.9,3.9,5.8)
 for t in (0.25,0.55,0.85): s.win(S,t,0.9,1.0,2.9); s.win(N,t,0.9,1.0,2.9); s.win(N,t,0.9,3.9,5.8)
 s.win(S,0.08,1.0,0.15,2.6,'door')
 for t in (0.3,0.7): s.win(((-0.5,0.0),(-4.5,0.0)),t,1.1,1.0,2.7)
 s.win(((-4.5,-0.5),(-9.0,-0.5)),0.5,2.6,0.1,2.7,'door')  # garage door
 s.win(((-4.5,-0.5),(-9.0,-0.5)),0.5,1.0,3.6,5.0)  # workshop window above
 s.win(((-9.0,5.0),(-9.0,-0.5)),0.5,1.0,3.6,5.0)
def refine(s):
 s.chimney(4.2,-3.1,6.8,9.2,0.95,mat='accent'); s.chimney(4.2,3.1,6.8,9.2,0.95,mat='accent')
 s.band(-0.5,9.0,-5.0,5.0,5.95,6.3,mat='trim',off=0.08)
 # Unevidenced columned porch removed: flat door surround/lintel only.
 s.box(9.0,9.25,-0.9,0.9,2.8,3.05,mat='trim')
 s.box(9.0,9.15,-0.85,-0.65,0,2.85,mat='trim'); s.box(9.0,9.15,0.65,0.85,0,2.85,mat='trim')
 # Documented blinds/shutters on east front, regular.
 for v in (-3.8,-1.8,1.8,3.8):
  for h0,h1 in ((1.0,2.9),(3.9,5.8)):
   s.box(9.0,9.12,v-0.78,v-0.52,h0,h1,mat='accent'); s.box(9.0,9.12,v+0.52,v+0.78,h0,h1,mat='accent')
 s.steps(((9.0,-5.0),(9.0,5.0)),0.5,w=1.8,top=0.35,n=2)
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.1m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
