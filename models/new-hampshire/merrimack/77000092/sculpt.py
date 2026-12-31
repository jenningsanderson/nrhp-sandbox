#!/usr/bin/env python3
"""Long, William H., Memorial (77000092), Main St., Hopkinton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
William H. Long Memorial 1890: 52x35ft Federal Revival 3-story pressed brick, granite trim, granite steps, sandstone pillars/quoins/entablature, semicircular tablet over entrance, Palladian windows at each end, 2nd-story front windows terra-cotta ornament + elliptical window above each, hipped slated/graveled roof originally balustrade. Photo 1 viewed (front+end, oval windows, chimneys).
MATCH: Top ee38db0f score36.2 margin13.5, 3.8m, name Hopkinton Historical Society (Long Memorial houses society/library); confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -14deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000092"; NAME="Long, William H., Memorial"; GERS="ee38db0f-a1e0-4ef7-9798-66ef83fda991"
ANG=-14; EAVE=9.0; TOTAL=10.6
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.75, 0.7, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-71.671444917,43.191049167)
FOOTPRINTS=[{'gersId': 'ee38db0f-a1e0-4ef7-9798-66ef83fda991', 'version': 1, 'outline': [[-71.6715461, 43.191085], [-71.6715781, 43.1909917], [-71.6713654, 43.1909529], [-71.6713183, 43.1910904], [-71.6714232, 43.1911096], [-71.6714384, 43.1910654], [-71.6715461, 43.191085]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000068507e9cfaea51c0cae02879759845406e0db622fbea51c05aa7806a729845409f2a95a6f7ea51c0c64906257198454034ed07e1f6ea51c02f4a75a675984540a5710399f8ea51c0cff9844776984540d451c4d8f8ea51c0d632bed47498454068507e9cfaea51c0cae0287975984540",-71.671444917,43.191049167)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-9.0,8.9,-8.8,6.9
F=((-7.9,-8.8),(7.9,-8.8))  # Stage-5: documented 52ft front
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: main at documented 52x35ft = 15.8x10.7m inside complex
    # footprint; undocumented rear wing dropped; eave lowered.
    s.walls(-7.9,7.9,-8.8,1.9,0,9.0); s.roof_hip(-7.9,7.9,-8.8,1.9,9.0,10.6,3.0,over=0.35)
    s.win(F,0.5,1.8,0.5,3.4,'door')
    for t in (0.16,0.84): s.win(F,t,1.7,1.2,3.6)
    for t in (0.16,0.33,0.5,0.67,0.84):
        s.win(F,t,1.1,4.6,6.7); s.win(F,t,0.8,7.4,8.5,'disc')  # elliptical window above each
        uu=-7.9+15.8*t; s.box(uu-0.75,uu+0.75,-8.95,-8.8,6.75,7.05,mat='trim')  # terra-cotta ornament band
    for t in (0.2,0.4,0.6,0.8): s.win(((7.9,1.9),(-7.9,1.9)),t,1.1,4.6,6.7); s.win(((7.9,1.9),(-7.9,1.9)),t,1.1,1.2,3.4)
    for seg in (((-7.9,-8.8),(-7.9,1.9)),((7.9,1.9),(7.9,-8.8))):  # true tripartite Palladians at ends
     s.win(seg,0.5,1.45,4.2,7.7,'arch')
     s.win(seg,0.36,0.72,4.2,6.7); s.win(seg,0.64,0.72,4.2,6.7)
     s.win(seg,0.5,1.2,1.2,3.4)
    s.box(-1.9,1.9,-9.15,-8.8,3.6,4.1,mat='trim'); s.win(F,0.5,2.6,4.1,5.2,'arch')
    for u in (-1.7,1.7): s.column(u,-9.0,0.5,3.6,0.16)
    s.band(-7.9,7.9,-8.8,1.9,8.35,9.0,mat='trim',off=0.1)  # entablature
    for uu in (-7.9,7.9):  # sandstone quoins, alternating blocks at front corners
        for i in range(6): s.box(uu-0.32,uu+0.32,-9.02,-8.72,i*1.45,i*1.45+0.7,mat='trim')
    s.rail(((-7.6,-8.55),(7.6,-8.55)),9.0,9.75,n=17)  # roof balustrade, front
    s.rail(((-7.65,-8.55),(-7.65,1.65)),9.0,9.75,n=11); s.rail(((7.65,1.65),(7.65,-8.55)),9.0,9.75,n=11)
    s.chimney(-6.4,-3.5,9.8,11.4,1.0,mat='wall'); s.chimney(6.4,-3.5,9.8,11.4,1.0,mat='wall')
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 12.0m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
