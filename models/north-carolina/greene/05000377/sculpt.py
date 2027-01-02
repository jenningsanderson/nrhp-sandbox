#!/usr/bin/env python3
"""Zachariah School (05000377), Wooten's Crossroads.
Evidence: NPS PDFs not digitized. Substitute: NRHP summary -- 1920 Rosenwald
school, one-story frame weatherboard, three classrooms; 1921 auditorium
removed c.1967-69 (not modelled); closed 1956. Window banks, entry position,
roof covering and chimney inferred from Rosenwald type (flagged).
MATCH: score 19.2, nearest 20.8 m, area 140.4 m2, margin 19.2; long narrow
footprint west of SR 1239 fits three-classroom school, identity held.
Frame u at 87.4 deg north along long facade, front (west) at -v; block
shifted north within footprint."""
import sys
from pathlib import Path
REF="05000377"; NAME="Zachariah School"; GERS="bd706b25-465c-4fce-babb-2b7839088f31"
ANG=87.4; EAVE=3.7; TOTAL=5.9; W=19.4; D=7.0
WALL=[0.92,0.90,0.84,1]; ROOF=[0.36,0.34,0.32,1]; ACCENT=[0.48,0.30,0.24,1]; TEXTURE="wood"
ANCHOR=(-77.69752853,35.52481733)
FOOTPRINTS=[{'gersId':GERS,'version':4,'outline':[[-77.6975292, 35.5247664], [-77.6974928, 35.5247653], [-77.6974852, 35.5249354], [-77.6975628, 35.5249377], [-77.6975712, 35.5247502], [-77.69753, 35.524749], [-77.6975292, 35.5247664]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000053808351a46c53c013059f8b2bc34140834cd7b8a36c53c0aec964822bc341406bdcf698a36c53c09fc14b1531c34140ff3971dea46c53c0fff7962831c341406aa8ac01a56c53c0e4c8b9032bc34140a67ede54a46c53c0eacda8f92ac3414053808351a46c53c013059f8b2bc34140",*ANCHOR)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-6.9,12.5,-3.5,3.5
F=((U1,V0),(U0,V0)); Bk=((U0,V1),(U1,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def massing(s):
    s.walls(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
def openings(s):
    for t in (0.10,0.24,0.38,0.62,0.76,0.90):          # classroom windows, west
        s.win(F,t,1.25,1.15,3.25)
    s.win(F,0.5,1.5,0.3,3.0,'door')
    for t in (0.08,0.18,0.28,0.42,0.52,0.62,0.76,0.86,0.94):  # east window bank
        s.win(Bk,t,1.15,1.15,3.25)
    s.win(Lf,0.5,1.0,1.3,3.1); s.win(Rt,0.5,1.0,1.3,3.1)
def refine(s):
    s.band(U0,U1,V0,V1,3.42,3.7,mat='trim',off=0.08)
    s.box(1.55,4.05,V0-1.5,V0,0.25,0.45,mat='trim')    # entry stoop (inferred)
    s.box(1.45,4.15,V0-1.65,V0-0.1,3.25,3.45,mat='roof')
    for u in (1.75,3.85): s.column(u,V0-1.35,0.45,3.25,0.09)
    s.chimney(2.8,0,4.6,6.4,0.65,mat='accent')
    s.steps(((U1,V0-1.5),(U0,V0-1.5)),0.355,w=1.9,top=0.45,n=3)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.7m/total 5.9m inferred one-story Rosenwald school; no Overture height.",
 photo_credit="NPS PDFs not digitized; web NRHP summary")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
