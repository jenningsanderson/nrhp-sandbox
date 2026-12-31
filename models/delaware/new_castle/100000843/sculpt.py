#!/usr/bin/env python3
"""Holly Oak (1503 Ridge Rd., Claymont).
Evidence: NPS Text Sec.7 + photos/photo-key viewed. 'Georgian-style,
three-bay, two-and-a-half-story, stone and frame dwelling' (1779);
Period I stone block with pedimented entry, 6/6 sash, belt course,
pedimented dormer, gable roof, large interior stuccoed chimney at SW
gable; Period IV c.1940 one-story stone sun porch; Period II/III/V
frame rear ell (composite siding, brown in photos), asphalt shingles.
Springhouse/garage are separate resources, not modelled.
MATCH: top candidate, exact name, score 57.8, dist 7.2 m, area 217.1 m2.
Frame ANG=38: u NE along SE facade, v NW inward. L footprint: front
strip v-11.9..-5.1 (Period I SW + sun porch NE, split at u=1.8 inferred
from photos), rear ell u-7.5..-1.5 extending to v=11.3.
Anchor = footprint ring vertex-mean, unverified."""
import math, sys
from pathlib import Path
REF="100000843"; NAME="Holly Oak"; GERS="aaaef97b-a94c-465c-a496-de221881912d"
ANG=38; EAVE=5.7; TOTAL=9.2
WALL=[0.52, 0.47, 0.4, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.34, 0.21, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-75.47796654285715, 39.783100985714285)
FOOTPRINTS=[
 {'gersId': 'aaaef97b-a94c-465c-a496-de221881912d', 'version': 2, 'outline': [[-75.4780617, 39.7831732], [-75.4781175, 39.7831398], [-75.4779513, 39.7829753], [-75.4777911, 39.7830709], [-75.4778391, 39.7831184], [-75.4779434, 39.7830561], [-75.4780617, 39.7831732]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000017be199098de52c0458df8043fe443404c89247a99de52c01699caec3de443402aa50cc196de52c0b389dd8838e4434079341f2194de52c082f9d0aa3be4434001d072ea94de52c0ab7246393de44340b315ea9f96de52c07737aa2e3be4434017be199098de52c0458df8043fe44340",-75.47796654285715,39.783100985714285)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    s.walls(-7.53,1.8,-11.8,-5.13,0,5.7)                     # Period I stone block
    s.roof_gable(-7.53,1.8,-11.8,-5.13,5.7,8.3,axis="u",over=0.35)
    s.walls(1.8,9.78,-11.86,-5.2,0,3.1)                      # Period IV stone sun porch
    s.roof_hip(1.8,9.78,-11.86,-5.2,3.1,4.6,inset=2.2,over=0.3)
    s.walls(-7.53,-1.5,-5.13,3.0,0,5.4,mat='accent')         # Period II frame rear ell (brown siding)
    s.roof_gable(-7.53,-1.5,-5.13,3.0,5.4,7.9,axis="v",over=0.3)
    s.walls(-7.53,-1.5,3.0,11.33,0,4.6,mat='accent')         # Period III/V far ell
    s.roof_gable(-7.53,-1.5,3.0,11.33,4.6,6.8,axis="v",over=0.3)
def openings(s):
    F=((-7.53,-11.8),(1.8,-11.8))
    W(s,*F,[0.2,0.82],1.05,1.0,3.1); W(s,*F,[0.51],1.1,0.15,2.7,"door")   # 3-bay facade, central door
    W(s,*F,[0.2,0.82],1.05,3.7,5.3)                                       # 2F, none over central bay
    W(s,(1.8,-11.86),(9.78,-11.86),[0.18,0.42,0.66,0.88],1.5,0.8,2.8)     # sun porch awning windows
    W(s,(9.78,-11.86),(9.78,-5.2),[0.35,0.7],1.4,0.8,2.8)
    W(s,(-7.53,-5.13),(-7.53,11.33),[0.18,0.45,0.72,0.92],1.0,1.1,3.0)    # ell SW side
    W(s,(-7.53,-5.13),(-7.53,3.0),[0.3,0.75],1.0,3.6,5.1)
    W(s,(-1.5,11.33),(-1.5,-5.13),[0.15,0.42,0.7,0.92],1.0,1.1,3.0)       # ell NE side
    W(s,(-1.5,3.0),(-1.5,-5.13),[0.35,0.75],1.0,3.6,5.1)
    W(s,(-7.53,11.33),(-1.5,11.33),[0.3,0.72],1.0,1.1,3.0); W(s,(-7.53,11.33),(-1.5,11.33),[0.5],0.9,3.4,4.4)
    W(s,(-7.53,-5.13),(-7.53,-11.8),[0.5],1.05,0.15,2.6,"door")           # SW gable door (stucco end)
    W(s,(-7.53,-5.13),(-7.53,-11.8),[0.5],1.0,3.7,5.3)
def refine(s):
    s.band(-7.53,1.8,-11.8,-5.13,3.25,3.5,mat='trim',off=0.1)   # stone belt course
    s.band(-7.53,1.8,-11.8,-5.13,5.42,5.72,mat='trim',off=0.14) # white box cornice
    s.dormer(-2.75,-11.55,"S",5.95,w=1.1,h=1.35,depth=1.5)      # pedimented front dormer
    s.dormer(-2.75,-5.4,"N",5.95,w=1.1,h=1.35,depth=1.5)        # rear dormer at ell junction
    s.chimney(-7.15,-8.45,5.0,9.2,w=1.15,mat='trim')            # large stuccoed SW gable chimney
    s.chimney(-4.5,2.6,6.5,8.7,w=0.85,mat='trim')               # ell chimney at Period II/V junction
    s.roof_gable(-3.85,-1.65,-12.75,-11.7,2.95,3.75,axis="v",over=0.12)  # pedimented entry porch
    s.column(-3.6,-12.55,0.2,2.95,0.09); s.column(-1.9,-12.55,0.2,2.95,0.09)
    s.steps(((-7.53,-11.8),(1.8,-11.8)),0.51,w=1.6,top=0.35,n=2)
    for u in (-5.67,0.15):                                      # paneled shutters, front windows
        for du in (-0.85,0.85): s.box(u+du-0.24,u+du+0.24,-11.98,-11.82,1.0,3.1,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Period I eave 5.7 m, ridge 8.3 m, SW chimney 9.2 m from 2.5-story proportions in photos; Overture height 4.87 m is below ridge, not used. Sun porch eave 3.1 m; rear ell eaves 5.4/4.6 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
