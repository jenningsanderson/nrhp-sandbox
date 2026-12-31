#!/usr/bin/env python3
"""Clay Memorial Library (100009441), 38 Main St., Jaffrey.
Evidence read/seen: NPS Text+Photos NOT digitized (placeholder PNG). Web evidence read: Clay Memorial Library 1895-96 Romanesque Revival by Henry Martyn Francis, 2.5-story red brick, decorative red sandstone trim, slightly projected entrance pavilion with wide semicircular arch, carved owls at arch ends, lettering above arch (not modelled), library first floor/town offices second, large modern rear addition 1980. Footprint named Jaffrey Public Library, class library.
MATCH: Top candidate e4b3d5b9 score51.2 dist2.8m name Jaffrey Public Library area541m2; 573m2 candidate 27m west rejected. Footprint includes rear addition; front block modelled NE, addition SW lower. Identity: confident (score>=34 + name).
Frame: u at -38deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="100009441"; NAME='Clay Memorial Library'; GERS="e4b3d5b9-1a32-4ced-baf0-a2134a6d3e02"
ANG=-38; EAVE=8.2; TOTAL=11.6
WALL=[0.58, 0.32, 0.25, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.72, 0.48, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-72.02451176666666,42.81606371666667)
FOOTPRINTS=[{'gersId': 'e4b3d5b9-1a32-4ced-baf0-a2134a6d3e02', 'version': 2, 'outline': [[-72.0245569, 42.8162346], [-72.0247315, 42.8159985], [-72.0245708, 42.8159346], [-72.0244838, 42.8160523], [-72.0244075, 42.816022], [-72.0243201, 42.8161403], [-72.0245569, 42.8162346]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000008991a57920152c08c6e18607a68454096eb6d33950152c0e38a8ba372684540f19b6791920152c06156838b7068454009128024910152c0ad29da6674684540bc9179e48f0152c08368ad6873684540ab88e4758e0152c04cb90c497768454008991a57920152c08c6e18607a684540",-72.02451176666666,42.81606371666667)
T,_th=uv_transform(ANG)
def massing(s):
 # Stage 5: 1980 rear addition differentiated -- low (4.6m), flat roof,
 # pale walls, rectangular ribbon windows vs historic brick hip block.
 s.walls(-4.0,13.0,-8.5,8.5,0,EAVE); s.roof_hip(-4.0,13.0,-8.5,8.5,EAVE,TOTAL,4.2,over=0.4)
 s.walls(11.0,15.2,-3.4,3.4,0,7.4); s.roof_gable(11.0,15.2,-3.4,3.4,7.4,10.2,axis="u",over=0.3)
 s.walls(-15.0,-4.0,-8.0,8.0,0,4.6,mat='trim')
 s.box(-15.3,-3.7,-8.3,8.3,4.6,5.0,mat='roof')  # flat addition roof
def openings(s):
 E=((15.2,-3.4),(15.2,3.4)); NE=((13.0,-8.5),(13.0,8.5)); N=((-4.0,8.5),(13.0,8.5)); S=((13.0,-8.5),(-4.0,-8.5))
 s.win(E,0.5,2.6,0.1,4.6,'arch'); s.win(E,0.5,1.6,0.1,3.8,'door')  # recessed entry in arch
 for t in (0.14,0.86): s.win(NE,t,1.3,1.1,4.2,'arch'); s.win(NE,t,1.2,5.2,7.6,'arch')
 for t in (0.2,0.45,0.7,0.9):
  s.win(N,t,1.25,1.1,4.2,'arch'); s.win(N,t,1.15,5.2,7.6,'arch')
  s.win(S,t,1.25,1.1,4.2,'arch'); s.win(S,t,1.15,5.2,7.6,'arch')
 for t in (0.2,0.5,0.8):
  s.win(((-15.0,8.0),(-4.0,8.0)),t,2.2,1.4,3.6); s.win(((-4.0,-8.0),(-15.0,-8.0)),t,2.2,1.4,3.6)
 s.win(((-15.0,8.0),(-15.0,-8.0)),0.5,2.2,1.4,3.6)
def refine(s):
 s.band(-4.0,13.0,-8.5,8.5,4.65,5.0,mat='accent',off=0.1); s.band(-4.0,13.0,-8.5,8.5,7.8,8.2,mat='accent',off=0.12)
 s.band(-15.0,-4.0,-8.0,8.0,4.6,5.15,mat='accent',off=0.08)  # addition parapet
 s.box(15.2,15.55,-2.2,2.2,4.9,5.5,mat='accent')  # lettering band (letters not modelled)
 s.box(15.2,15.65,-2.75,-2.25,4.3,5.0,mat='accent'); s.box(15.2,15.65,2.25,2.75,4.3,5.0,mat='accent')  # carved owls approx.
 s.steps(((15.2,-3.4),(15.2,3.4)),0.5,w=3.4,top=0.45,n=3)
 s.chimney(2.0,0,10.2,12.8,1.0,mat='wall')
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 11.6m from 2.5-story Romanesque form; no Overture height used.',photo_credit='not digitized; web descriptions (NH DHR newsletter/town assessment summary)')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
