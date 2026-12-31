#!/usr/bin/env python3
"""Derby Shop--Goodnow Pail Factory--Holman & Merriman Machine Shop--L. A. Carpenter Machine Shop--Streeter Shop (07001260), 63 Canal St., Hinsdale.
Evidence read/seen: NPS Text Section 7 read + Photos PDF p.1 viewed (east gable/clerestory from Canal St): 1837 3-story brick monitor/clerestory factory, 8-bay x 3-bay, faces south on north side of Canal St parallel to street, granite foundation, common-bond brick, four-tier corbelled cornice, side-gable slate clerestory roof wood clapboard clerestory with paired sliding 6-pane windows, corbelled interior brick chimneys at ridge ends + exterior rear chimneys, 12/12 front+west gable sash granite lintels, off-center front double door fifth bay, 1-story shed addition spanning west gable.
MATCH: Chosen nearest 0914e969 score14.0 dist26.0m area113m2 bbox22x7.8m: length/depth fit 8x3 bays and E-W street-parallel orientation; 15x8.9m candidate at 38.8m too short for 8 bays, rejected. 25-50m band but size/orientation/nearest convergence - identity_held strongly. Identity: assumptive identity_held (26m, size/orientation convergence).
Frame: u at -3deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="07001260"; NAME='Derby Shop--Goodnow Pail Factory--Holman & Merriman Machine Shop--L. A. Carpenter Machine Shop--Streeter Shop'; GERS="0914e969-acba-4c36-b03a-51a2efae9bb0"
ANG=-3; EAVE=8.6; TOTAL=11.6
WALL=[0.55, 0.34, 0.27, 1]; ROOF=[0.33, 0.35, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-72.4742099,42.7878977)
FOOTPRINTS=[{'gersId': '0914e969-acba-4c36-b03a-51a2efae9bb0', 'version': 4, 'outline': [[-72.4743369, 42.787933], [-72.4743447, 42.7878853], [-72.4740829, 42.7878624], [-72.4740751, 42.7879101], [-72.4743369, 42.787933]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004e3228895b1e52c0373811fdda644540fb61dfa95b1e52c0e43fee6cd9644540f1c5cd5f571e52c0c1dfd4acd86445404496163f571e52c013d8f73cda6445404e3228895b1e52c0373811fdda644540",-72.4742099,42.7878977)
T,_th=uv_transform(ANG)
def massing(s):
 # Stage 5: identity still unproven (26m/score14, noted); geometry refit to
 # 21.8x6.8m footprint, clerestory in pale wood-clapboard trim not brick.
 s.walls(-8.5,10.7,-3.3,3.3,0,EAVE)
 s.roof_shed_v(-8.5,10.7,-3.3,-1.6,8.6,10.0,over=0.25); s.roof_shed_v(-8.5,10.7,1.6,3.3,10.0,8.6,over=0.25)
 s.walls(-8.5,10.7,-1.6,1.6,10.0,11.0,mat='trim'); s.roof_gable(-8.5,10.7,-1.6,1.6,11.0,TOTAL,axis="u",over=0.2)
 s.walls(-10.7,-8.5,-3.1,3.1,0,3.4); s.roof_shed_u(-10.7,-8.5,-3.1,3.1,3.0,3.8,over=0.2)
def openings(s):
 S=((10.7,-3.3),(-8.5,-3.3)); N=((-8.5,3.3),(10.7,3.3)); E=((10.7,-3.3),(10.7,3.3)); W=((-8.5,3.3),(-8.5,-3.3))
 for i in range(8):
  t=(i+0.5)/8
  if i!=4: s.win(S,t,1.05,0.9,3.1)
  s.win(S,t,1.05,3.9,6.0); s.win(S,t,1.05,6.7,8.3)
  s.win(N,t,1.0,3.9,6.0); s.win(N,t,1.0,6.7,8.3)
 s.win(S,4.5/8,1.6,0.1,3.2,'door'); s.win(N,3.5/8,1.1,2.6,5.2,'door')
 for t in (0.3,0.7): s.win(E,t,1.0,3.9,6.0); s.win(W,t,1.0,6.7,8.3)
 s.win(E,0.5,1.0,0.1,2.6,'door')
 # Paired sliding 6-pane clerestory sash: two narrow lights per bay, regular.
 CS=((10.7,-1.6),(-8.5,-1.6)); CN=((-8.5,1.6),(10.7,1.6))
 for i in range(8):
  for d in (-0.028,0.028):
   t=(i+0.5)/8+d; s.win(CS,t,0.55,10.15,10.85); s.win(CN,t,0.55,10.15,10.85)
def refine(s):
 # Granite foundation + banked south front plinth (3-story front/2-story rear).
 s.band(-8.5,10.7,-3.3,3.3,0,0.95,mat='accent',off=0.12)
 s.box(-8.5,10.7,-3.75,-3.3,0,0.9,mat='trim')
 # Four-tier corbelled cornice as stepped bands.
 for h0,h1,off in ((7.85,8.1,0.08),(8.1,8.35,0.14),(8.35,8.62,0.2)):
  s.band(-8.5,10.7,-3.3,3.3,h0,h1,mat='wall',off=off)
 s.chimney(-7.8,0,11.0,12.8,0.85,mat='wall'); s.chimney(9.9,0,11.0,12.8,0.85,mat='wall')
 s.chimney(-6.0,3.55,0,9.6,0.8,mat='wall'); s.chimney(8.0,3.55,0,9.6,0.8,mat='wall')
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/total 11.6m clerestory ridge from 3-story form + photo proportion; no Overture height used.',photo_credit='NRHP nomination Photos PDF')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
