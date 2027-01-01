#!/usr/bin/env python3
"""Utah Territorial Capitol (Center St. between Main and 100 West St., Fillmore).
Evidence: 1852-55 red sandstone Territorial Capitol south wing only built (planned central mass + 4 wings), 60x40ft three stories, eight rooms/floor, legislative chamber top, copper roof renewed 1927, annex 1932. Photo viewed: flat/low roof heavy cornice, quoins, regular sash 3 floors, three chimneys, side entrance porch stairs.
MATCH: Nearest 8.8m score 31.2, named 'Territorial Statehouse State Park Museum', 416.8m2 includes annex; wing sculpted within trace, identity held for merged annex.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="70000625"; NAME='Utah Territorial Capitol'; GERS="e3a94e7b-c9c7-42c1-a7be-0d552d725d60"
ANG=0; EAVE=9.6; TOTAL=13.6
WALL=[0.6, 0.3, 0.22, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="ashlar"
ANCHOR=(-112.3250361, 38.9677171)
FOOTPRINTS=[
 {'gersId': 'e3a94e7b-c9c7-42c1-a7be-0d552d725d60', 'version': 1, 'outline': [[-112.3249258, 38.9678158], [-112.3251467, 38.9678156], [-112.3251464, 38.9676184], [-112.3249255, 38.9676186], [-112.3249258, 38.9678158]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001b289595cb145cc0aac65c63e17b4340c0b91a34cf145cc08147af61e17b4340609ad832cf145cc0018173ebda7b4340bc085394cb145cc02b0021edda7b43401b289595cb145cc0aac65c63e17b4340",-112.3250361,38.9677171)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-9.6,9.6,-10.9,10.9  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+2,b-2,c+2,d-2,0,9.6); s.box(a+1.6,b-1.6,c+1.6,d-1.6,9.6,10.15,mat='roof')
    s.roof_hip(a+2,b-2,c+2,d-2,10.1,11.2,3.5,over=0.2)
    s.box(b-2,b+0.4,c+4.6,d-4.6,0,0.55,mat='trim')  # side porch deck; 1932 annex excluded
    # identity: openings/features

    for seg in [((a+2,c+2),(b-2,c+2)),((b-2,d-2),(a+2,d-2))]:
        for h0,h1 in [(1.2,3.4),(4.4,6.6),(7.4,9.2)]: W(seg,[.18,.4,.62,.84],1.1,h0,h1)
    for seg in [((b-2,c+2),(b-2,d-2)),((a+2,d-2),(a+2,c+2))]:
        for h0,h1 in [(1.2,3.4),(4.4,6.6),(7.4,9.2)]: W(seg,[.3,.7],1.1,h0,h1)
    W(((b-2,c+2),(b-2,d-2)),[.5],1.5,0.4,3.4,'door')
    # materials/refinement

    s.band(a+2,b-2,c+2,d-2,9.15,9.65,off=0.28); s.band(a+2,b-2,c+2,d-2,3.7,4.0,off=0.12); s.band(a+2,b-2,c+2,d-2,6.9,7.2,off=0.12)
    for u,v in [(a+2.3,c+2.3),(a+2.3,d-2.3),(b-2.3,c+2.3),(b-2.3,d-2.3)]: s.box(u-0.4,u+0.4,v-0.4,v+0.4,0,9.6,mat='trim')
    for u in (-4.5,0,4.5): s.chimney(u,0,9.6,13.6,1.15,mat='accent')
    s.steps(((b-2,c+2),(b-2,d-2)),0.5,w=2.2,top=0.8,n=5)
    # Stage 5: third-story sash emphasis, heavy cornice/quoins, side porch (annex removed above)
    for seg in [((a+2,c+2),(b-2,c+2)),((b-2,d-2),(a+2,d-2))]: W(seg,[.29,.51,.73],1.05,7.4,9.2)
    s.band(a+2,b-2,c+2,d-2,9.55,10.15,off=0.34)
    for u,v in [(a+2.25,c+2.25),(a+2.25,d-2.25),(b-2.25,c+2.25),(b-2.25,d-2.25)]:
        for h in (1.2,3.6,6.0,8.4): s.box(u-0.42,u+0.42,v-0.42,v+0.42,h,h+0.9,mat='trim')
    s.roof_hip(b-2.2,b+0.7,c+4.4,d-4.4,3.6,4.5,1.0,over=0.25)
    for v in (c+5.1,0,d-5.1): s.column(b+0.25,v,0.55,3.6,0.16)
    s.rail(((b+0.25,c+5.1),(b+0.25,d-5.1)),0.55,1.45,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m three stories, roof 11.2, chimneys 12.4 from photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
