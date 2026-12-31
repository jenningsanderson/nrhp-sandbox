#!/usr/bin/env python3
"""Green River Presbyterian Church (134 W. Third Ave., Green River).
Evidence: Green River Presbyterian Church (1907): Late Gothic Revival wood frame on rusticated stone foundation, clapboard siding, intersecting wings with tower set into entrance angle; principal wing nearly two stories, broad steeply pitched gable; front projecting wing story-and-a-half same pointed roof; tower full two stories, hipped roof clipped at corners by square battlements protruding below apex, round-arched paired second-story tower windows with small round windows above under decorative pointed arches, flared hipped canopy over tower door, large pointed-arch window front gable.
MATCH: REASSIGNED by name/form: candidate named Green River Bible Church, 291 m2, 28.8x13.6 m intersecting-wing trace, 90.0 m from NRHP point (point mislocated); nearer small unnamed footprints rejected. Identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="88002998"; NAME='Green River Presbyterian Church'; GERS="bcf58ee4-178e-44bb-bc42-3fe265ce2b88"
ANG=0; EAVE=5.4; TOTAL=11.8
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.36, 0.31, 0.28, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-110.16674584, 38.99571185)
FOOTPRINTS=[
 {'gersId': 'bcf58ee4-178e-44bb-bc42-3fe265ce2b88', 'version': 1, 'outline': [[-110.1666195, 38.9957836], [-110.1669516, 38.9957799], [-110.1669502, 38.995707], [-110.1668119, 38.9957086], [-110.166811, 38.9956606], [-110.1666942, 38.9956619], [-110.1666946, 38.9956817], [-110.1666531, 38.9956822], [-110.1666539, 38.9957263], [-110.1666184, 38.9957267], [-110.1666195, 38.9957836]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000ed8d5e4a98a5bc053f245d6757f4340f480c355af8a5bc0d0413cb7757f4340e243e44faf8a5bc0fbb2b453737f43405ac5d10bad8a5bc048ac2061737f43403c670b08ad8a5bc0377579ce717f4340b45b261eab8a5bc0c62f61d9717f4340dedad31fab8a5bc0e35c797f727f4340bb91c371aa8a5bc0cb1aab83727f43400e901e75aa8a5bc030229bf5737f43405cba38e0a98a5bc08320f6f8737f43400ed8d5e4a98a5bc053f245d6757f4340",-110.16674584,38.99571185)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.band(-14.1,10.75,-5.2,7.45,0,0.8,mat='accent',off=0.12)  # rusticated stone foundation perimeter, no slab
    s.walls(-14.0,2.0,-5.0652,7.3312,0.8,5.4)  # principal wing west
    s.roof_gable(-14.0,2.0,-5.0652,7.3312,5.4,9.8,axis='u',over=0.45)  # broad steep gable
    s.walls(4.0,10.6257,-4.2,3.4,0.8,4.6); s.roof_gable(4.0,10.6257,-4.2,3.4,4.6,8.4,axis='u',over=0.4)  # front projecting wing east
    s.walls(1.2,4.6,-3.4,0.6,0.8,9.6)  # full two-story tower in entrance angle
    s.roof_hip(1.2,4.6,-3.4,0.6,9.6,11.8,1.05,over=0.35)  # hipped tower roof
    W((10.6257,-4.2),(10.6257,3.4),[0.5],2.45,1.55,7.05,'gothic')  # large front pointed-arch window, enlarged
    for t in (0.2,0.45,0.7): W((-14.0,-5.0652),(2.0,-5.0652),[t],0.95,1.9,4.7,'gothic'); W((-14.0,7.3312),(2.0,7.3312),[t],0.95,1.9,4.7,'gothic')
    W((4.6,-3.4),(4.6,0.6),[0.34,0.66],0.82,5.6,8.35,'arch'); W((1.2,0.6),(4.6,0.6),[0.34,0.66],0.82,5.6,8.35,'arch')  # paired round-arch tower windows, taller
    W((4.6,-3.4),(4.6,0.6),[0.5],1.2,0.8,3.4,'door')  # tower door
    for u,v in ((1.45,-3.15),(4.35,-3.15),(1.45,0.35),(4.35,0.35)): s.box(u-0.36,u+0.36,v-0.36,v+0.36,9.55,11.35,mat='wall')  # square battlements clipping hip corners
    s.roof_hip(4.6,6.35,-3.05,0.25,3.65,4.5,0.65,over=0.3)  # flared hipped door canopy, enlarged
    s.win(((4.6,-3.4),(4.6,0.6)),0.5,0.7,8.65,9.35,'disc'); s.win(((1.2,0.6),(4.6,0.6)),0.5,0.7,8.65,9.35,'disc')  # small round tower windows
    s.steps(((4.6,-3.4),(4.6,0.6)),0.5,w=1.8,top=0.8,n=4)
    s.band(1.2,4.6,-3.4,0.6,9.25,9.62,mat='trim',off=0.1)  # tower cornice below battlements
    for u,v in ((-14.0,-5.0652),(-14.0,7.3312),(10.6257,-4.2),(10.6257,3.4)): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0.8,5.0,mat='trim')  # corner boards
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4/ridge 9.8/tower 10.6 m photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
