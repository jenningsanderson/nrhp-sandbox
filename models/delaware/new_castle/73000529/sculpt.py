#!/usr/bin/env python3
"""Mermaid Tavern (NE of Newark on DE 7, Newark). Evidence: Section 7: 'two-story stone structure with a frame addition'; 'log house was rebuilt in stone around 1725 to form the first section of the building and was enlarged circa 1750 and in the early nineteenth century'; 'exterior stone has been covered with stucco'; 'older two-story stone section is composed of two bays, with irregular fenestration. This section has been extended by a three-bay frame wing of similar proportions. To the rear is a frame lean-to wing that extends the roofline of the main structure'; 'most of the windows are glazed with six-over-six sash, except in the south end wall where each sash is single-pane'. Photo viewed: stucco gable end with door under small hood porch and attic window, long facade with stucco two-bay section then frame three-bay wing under one gable roof, end chimney. MATCH: Top candidate chosen: exact name, score 60.9, dist 4.1 m. Identity confident. Footprint main rectangle plus small ESE projection (lean-to/porch zone); Mermaid Professional Center candidate rejected by name/use and distance. Stone/frame split placed with stone at the WNW (u+) end per photo; split point inferred from bay counts. Frame u at 149 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000529"; NAME='Mermaid Tavern'; GERS="8caff83f-a73b-426c-afae-ee589b30a192"
ANG=149; EAVE=6.4; TOTAL=9.2
WALL=[0.76, 0.7, 0.6, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-75.6944349857143, 39.74277852857143)
FOOTPRINTS=[
 {'gersId': '8caff83f-a73b-426c-afae-ee589b30a192', 'version': 2, 'outline': [[-75.6943559, 39.7428108], [-75.6945249, 39.7428896], [-75.6946026, 39.7427912], [-75.6944018, 39.7426975], [-75.694386, 39.7427175], [-75.6944178, 39.7427323], [-75.6943559, 39.7428108]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000003892ba5370ec52c0cc8e9e6c14df43407ef0901873ec52c0ee44a40117df4340dcad765e74ec52c0d8e033c813df434025523f1471ec52c015a930b610df43403733fad170ec52c05c55f65d11df4340a8305b5771ec52c068171dda11df43403892ba5370ec52c0cc8e9e6c14df4340",-75.6944349857143,39.74277852857143)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-4.1,13.1,-6.7,6.3,0,0.35,mat='trim')
    # Two-story main block is 17.0 x 8.0 m (length ~twice gable width, per
    # photo); the rear 4.8 m of the footprint is the one-story frame lean-to
    # whose shed roof continues the main rear slope to a 3.0 m eave.
    s.walls(-4.0,13.0,-1.8,6.2,0,6.4)                     # stone (u+) + frame wing, one roofline
    s.roof_gable(-4.0,13.0,-1.8,6.2,6.4,9.2,axis="u",over=0.4)
    s.walls(-4.0,13.0,-6.6,-1.8,0,3.0,mat='trim',sides="SEW")  # rear frame lean-to
    s.roof_shed_v(-4.0,13.0,-6.6,-1.8,3.0,6.4,over=0.3)
    s.walls(-7.1,-4.0,3.6,6.2,0,2.9,mat='trim')           # small frame projection in footprint
    s.roof_shed_u(-7.1,-4.0,3.6,6.2,2.9,3.6,over=0.2)
def openings(s):
    # NE long front (v=6.2): three frame bays (u-) + two stone bays (u+)
    W(s,((-4.0,6.2),(13.0,6.2)),[0.12,0.30,0.48,0.68,0.86],0.95,3.9,6.0)
    W(s,((-4.0,6.2),(13.0,6.2)),[0.12,0.30,0.68,0.86],0.95,0.95,3.2)
    W(s,((-4.0,6.2),(13.0,6.2)),[0.48],1.1,0.15,2.85,"door")
    W(s,((13.0,6.2),(13.0,-1.8)),[0.22,0.68],0.95,3.9,6.0); W(s,((13.0,6.2),(13.0,-1.8)),[0.68],0.95,0.95,3.2)
    W(s,((13.0,6.2),(13.0,-1.8)),[0.45],1.05,0.15,2.8,"door")       # gable-end door in photo
    W(s,((13.0,6.2),(13.0,-1.8)),[0.5],0.65,6.9,8.1)                # attic window
    W(s,((-4.0,-1.8),(-4.0,3.6)),[0.35,0.75],0.95,1.0,3.2); W(s,((-4.0,-1.8),(-4.0,3.6)),[0.35,0.75],0.95,3.9,6.0)
    W(s,((13.0,-6.6),(-4.0,-6.6)),[0.15,0.38,0.62,0.85],0.9,0.95,2.55)  # lean-to rear windows
    W(s,((13.0,-6.6),(13.0,-1.8)),[0.5],0.9,0.95,2.55); W(s,((-4.0,-1.8),(-4.0,-6.6)),[0.5],0.9,0.12,2.4,"door")
def refine(s):
    s.band(-4.0,13.0,-1.8,6.2,6.15,6.4,mat='trim',off=0.09)
    s.seg((-4.0,6.2),(6.0,6.2),0,6.4,mat='trim',off=0.03)  # white frame/siding wing vs stucco stone
    s.seg((-4.0,3.6),(-4.0,-1.8),0,6.4,mat='trim',off=0.03)
    s.box(5.9,6.15,-1.9,6.3,0,6.4,mat='trim')             # stone/frame junction strip (inferred split)
    s.chimney(6.0,2.2,8.4,10.0,w=0.85); s.chimney(-3.5,2.2,8.2,9.8,w=0.8)
    s.roof_gable(13.0,14.1,1.2,3.6,3.0,3.75,axis="u",over=0.12)  # gable-end door hood
    s.column(13.9,1.45,0.25,3.0,0.08); s.column(13.9,3.35,0.25,3.0,0.08)
    s.steps(((13.0,6.2),(13.0,-1.8)),0.45,w=1.7,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m, ridge 9.2 m (two stories) from photo; Overture height 3.91 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
