#!/usr/bin/env python3
"""Old Stone Tavern (Main St., Little Creek).
Evidence: NPS Text Sec.7 + Photos pp.1,5 (west front),3 (rear frame wing). 'five-bay, one-room-deep, two-story Georgian building constructed of dressed stone. At the eave line, a corbelled cornice of rubbed brick... distinguishes the west, or front, facade. The roof is pierced by three dormers... A portico of recent date covers the first story of the three center bays... On the east facade is a two-story frame wing... south facade is an unbroken stone wall'. Photos: stone walls, three gabled dormers, flat portico on columns, end chimneys.
MATCH: Top candidate accepted: exact Overture name 'Old Stone Tavern', score 67.8, dist 22.2 m, 101.6 m2 rectangle 15.0x6.8 m = stone main block only. East two-story frame wing and its porch are NOT in the footprint and are not modelled (footprint problem: wing excluded). Identity confident by name + one-room-deep proportions.
Frame u at -71.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000499"; NAME="Old Stone Tavern"; GERS="8ba4d7fe-d918-4c26-a94b-e723bf013467"
ANG=-71.5; EAVE=6.0; TOTAL=9.9
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-75.44693955, 39.164055075)
FOOTPRINTS=[
 {'gersId': '8ba4d7fe-d918-4c26-a94b-e723bf013467', 'version': 2, 'outline': [[-75.4468748, 39.1640003], [-75.4469301, 39.164129], [-75.4470043, 39.1641099], [-75.446949, 39.1639811], [-75.4468748, 39.1640003]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000005dac29899dc52c060843af6fd94434046c6b4809adc52c0a0a9d72d02954340f86aecb79bdc52c094b99e8d01954340b77efacf9adc52c0c0d42a55fd94434005dac29899dc52c060843af6fd944340",-75.44693955,39.164055075)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7.5,7.5,-3.4,3.4,0,6.0)  # five-bay one-room-deep dressed-stone main block
    s.roof_gable(-7.5,7.5,-3.4,3.4,6.0,8.9,axis="u",over=0.35)  # steep gable, ridge N-S
    s.box(-4.6,4.6,-5.05,-3.4,3.05,3.32,mat='roof')  # flat portico roof, three center bays (west front v=-3.4)
    # Two-story shiplap frame wing on east facade (Sec.7 + photo p.3); NOT in Overture
    # footprint (too-small), size/position estimated from photo, labelled inferred.
    s.walls(-0.5,4.0,3.4,9.4,0,5.4,mat='trim',sides="NEW")
    s.roof_gable(-0.5,4.0,3.4,9.4,5.4,7.4,axis="v",over=0.25,gable='trim')
    # Porch along south facade of wing, turning corner onto east facade of main block
    s.box(4.0,5.5,3.4,9.4,0,0.25,mat='trim'); s.box(4.0,7.5,3.4,4.9,0,0.25,mat='trim')
    s.roof_shed_u(4.0,5.5,3.4,9.4,3.1,2.7,over=0.15)
    s.roof_shed_v(4.0,7.5,3.4,4.9,3.1,2.7,over=0.15)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-7.5,-3.4),(7.5,-3.4),[0.1,0.3,0.7,0.9],1.05,0.95,2.85)  # west front ground
    W((-7.5,-3.4),(7.5,-3.4),[0.5],1.2,0.15,2.95,"door")  # center door under portico
    W((-7.5,-3.4),(7.5,-3.4),[0.1,0.3,0.5,0.7,0.9],1.05,3.9,5.65)  # west upper five bays
    W((7.5,3.4),(-7.5,3.4),[0.9],1.0,0.95,2.8)  # east facade north of wing only (no invented 5-bay rear)
    W((7.5,3.4),(-7.5,3.4),[0.1],1.1,0.25,2.8,"door")  # door under porch wrap, south of wing
    W((7.5,3.4),(-7.5,3.4),[0.1,0.9],1.0,3.9,5.65)
    W((4.0,9.4),(4.0,3.4),[0.4],0.9,3.6,5.0)  # wing south face upper (photo p.3)
    W((4.0,9.4),(4.0,3.4),[0.65],0.9,0.9,2.6)  # wing south face lower, offset as photographed
    W((-0.5,9.4),(4.0,9.4),[0.5],0.9,0.9,2.6); W((-0.5,9.4),(4.0,9.4),[0.5],0.9,3.6,5.0)  # wing east end
    W((-0.5,3.4),(-0.5,9.4),[0.5],0.9,0.9,2.6); W((-0.5,3.4),(-0.5,9.4),[0.5],0.9,3.6,5.0)  # wing north face
    W((7.5,-3.4),(7.5,3.4),[0.35,0.65],0.8,6.6,7.7)  # south gable attic pair; wall below unbroken
    W((-7.5,3.4),(-7.5,-3.4),[0.35,0.65],0.8,6.6,7.7)  # north gable attic pair
    W((-7.5,3.4),(-7.5,-3.4),[0.5],0.95,3.9,5.6)  # north gable upper

def refine(s):
    for u in (-4.5,0,4.5): s.dormer(u,-2.55,"S",5.55,w=1.25,h=1.55,depth=1.5)  # three front dormers
    s.band(-7.5,7.5,-3.4,3.4,5.72,6.0,mat='trim',off=0.1)  # corbelled rubbed-brick cornice
    s.chimney(-7.05,0,6.0,9.9,w=1.2); s.chimney(7.05,0,6.0,9.9,w=1.2)  # stone end chimneys
    for u in (-4.25,-1.45,1.45,4.25): s.column(u,-4.8,0.3,3.05,0.11)  # portico columns
    for v in (4.2,6.4,8.6,9.25): s.column(5.35,v,0.25,2.7,0.09)  # wing porch columns
    for u in (5.6,7.3): s.column(u,4.75,0.25,2.7,0.09)  # porch-wrap columns
    s.steps(((-7.5,-3.4),(7.5,-3.4)),0.5,w=2.0,top=0.35,n=2)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0 m, ridge 8.9 m, chimneys 9.9 m (2 stories+finished attic with dormers, Photos pp.1,5). Overture height 3.04 m not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
