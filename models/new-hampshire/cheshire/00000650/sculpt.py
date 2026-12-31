#!/usr/bin/env python3
"""Lawrence Farm (00000650), 9 Lawrence Rd., Troy.
Evidence read/seen: NPS Text Section 7 read + Photos PDF p.1 viewed (house facing NW): c.1806 1.5-story center-chimney cape 4x5 bays, clapboard, asphalt gable close eaves, front roof slope extended as porch on chamfered posts, 6-panel center door+transom, 6/9 first-floor and 6/6 gable sash with shutters, long 1-story rear ell, mid-19th-c. high-posted 6-bay north wing with two ridge stove chimneys, detached horse barn (not in footprint, not modelled).
MATCH: Top candidate 857868b7 score42.6 dist27.4m area137m2 polygon-overlap1.00; distant candidates >140m rejected. Footprint smaller than full connected complex; model rooted inside it, ell compressed. Identity: confident (score>=34).
Frame: u at -4deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="00000650"; NAME='Lawrence Farm'; GERS="857868b7-1325-4fed-b5b0-f793f61f869c"
ANG=-4; EAVE=3.2; TOTAL=5.6
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.45, 0.25, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1853526125,42.845299125)
FOOTPRINTS=[{'gersId': '857868b7-1325-4fed-b5b0-f793f61f869c', 'version': 4, 'outline': [[-72.18532, 42.8453184], [-72.1854863, 42.8453453], [-72.1854998, 42.8453003], [-72.1853412, 42.8452747], [-72.1853496, 42.8452465], [-72.1852703, 42.8452337], [-72.185241, 42.8453313], [-72.1853127, 42.8453428], [-72.18532, 42.8453184]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ddd26a48dc0b52c0805ab164336c4540c916ee01df0b52c0e5a95846346c4540889a8d3adf0b52c045e6dbcc326c45407d2656a1dc0b52c06f511cf6316c4540e89491c4dc0b52c07c478d09316c4540e3daf577db0b52c0117d2d9e306c4540373811fdda0b52c080e4e7d0336c45402482cc29dc0b52c05cf45f31346c4540ddd26a48dc0b52c0805ab164336c4540",-72.1853526125,42.845299125)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(1.5,10.0,-4.2,4.2,0,EAVE); s.roof_gable(1.5,10.0,-4.2,4.2,EAVE,TOTAL,axis="v",over=0.25)
 s.walls(-9.5,1.5,0.6,4.6,0,3.6); s.roof_gable(-9.5,1.5,0.6,4.6,3.6,5.4,axis="u",over=0.25)
 s.walls(-9.0,1.5,-4.4,-0.6,0,2.7); s.roof_gable(-9.0,1.5,-4.4,-0.6,2.7,4.0,axis="u",over=0.2)
def openings(s):
 F=((10.0,-4.2),(10.0,4.2)); S=((10.0,-4.2),(1.5,-4.2)); N=((1.5,4.6),(-9.5,4.6))
 for t in (0.18,0.38,0.62,0.82): s.win(S,t,0.85,0.9,2.5)
 s.win(S,0.5,1.05,0.1,2.45,'door')
 for t in (0.3,0.7): s.win(F,t,0.8,0.9,2.5); s.win(F,t,0.8,3.6,5.0)
 s.win(F,0.5,0.95,0.1,2.4,'door')
 for t in (0.12,0.28,0.44,0.6,0.76,0.9): s.win(N,t,0.8,0.9,2.5); s.win(N,t,0.8,2.8,4.1)
def refine(s):
 s.chimney(5.7,0.4,4.6,6.6,0.9,mat='accent'); s.chimney(-2.5,2.6,4.4,6.0,0.6,mat='accent'); s.chimney(-7.5,2.6,4.4,6.0,0.6,mat='accent')
 s.box(1.5,10.0,-5.3,-4.2,2.55,2.75,mat='roof')
 for u in (2.2,4.6,7.0,9.4): s.column(u,-5.15,0,2.55,0.09)
 s.band(1.5,10.0,-4.2,4.2,0,0.45,mat='trim',off=0.05)
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m/total 5.6m from 1.5-story cape form + photo proportion; no Overture height used.',photo_credit='NRHP nomination Photos PDF')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
