#!/usr/bin/env python3
"""Post Mills Church (92001489), Thetford, Orange County, VT.
Evidence: Post Mills Church 1818/remodelled 1855, gable-front clapboard Greek Revival, 40x50ft 3x3 bay, faces south, three-bay projecting pedimented pavilion twin entrances, paneled pilasters, full entablature with box-pew-door frieze, steel standing-seam gable roofs, concrete-block foundation exposed sides/rear (Sec.7). Pavilion doors outer bays, central 6/6 + signboard, three 8/8 second story. Three-stage tower: square clapboard base clock faces, balustrade, open octagonal arcaded belfry Doric columns, octagonal louvered stage elliptical bellcast roof pinnacle rooster weathervane. Sides three two-story 15/15/15 shuttered windows. Photos 1-3 viewed.
Match: point-in-footprint score 90, nearest by 97m.
Footprint problem: none.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -88.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='92001489'; NAME='Post Mills Church'; GERS='bfb588cc-ceb2-40a4-a87d-a96d025bb785'
ANG=-88.0; EAVE=6.4; TOTAL=22.05
WALL=[0.94, 0.93, 0.9]; ROOF=[0.5, 0.52, 0.54]; ACCENT=[0.14, 0.15, 0.14]; TEXTURE='clapboard'
ANCHOR=(-72.25181087499999, 43.8874692)
FOOTPRINTS=[
 {'gersId': 'bfb588cc-ceb2-40a4-a87d-a96d025bb785', 'version': 1, 'outline': [[-72.251706, 43.8874043], [-72.2517159, 43.8875415], [-72.2519157, 43.8875341], [-72.2519059, 43.8873969], [-72.251706, 43.8874043]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('010300000001000000050000003f8d7bf31b1052c0366acf7696f145408698011d1c1052c0e02bbaf59af14540553607631f1052c0dbcaa6b79af14540d88aec391f1052c03009bc3896f145403f8d7bf31b1052c0366acf7696f14540',-72.25181087499999,43.8874692)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-6.4,7.6,0,6.4)
    s.roof_gable(-6.1,6.1,-7.6,7.6,6.4,10.0,axis="v")
    s.walls(-4.6,4.6,-7.6,-6.4,0,6.4)
    s.roof_gable(-4.6,4.6,-7.6,-5.6,6.4,8.9,axis="v")
    s.walls(-1.8,1.8,-7.0,-3.8,8.4,13.2,mat="trim")  # slimmer clock-stage tower base
    for u in (-3.1,3.1):
        s.win(((-4.6,-7.6),(4.6,-7.6)),(u+4.6)/9.2,1.25,0.35,2.85,"door")
        s.win(((-4.6,-7.6),(4.6,-7.6)),(u+4.6)/9.2,1.15,3.9,6.0)
    s.win(((-4.6,-7.6),(4.6,-7.6)),0.5,1.15,0.9,3.4); s.win(((-4.6,-7.6),(4.6,-7.6)),0.5,1.15,3.9,6.0)
    for x in (-6.1,6.1):
        for v in (-3.4,0.6,4.6):
            s.win(((x,-6.4),(x,7.6)),(v+6.4)/14,1.3,0.95,5.3)
            s.box(x-0.06,x+0.06,v-1.08,v-0.74,0.95,5.3,mat="accent"); s.box(x-0.06,x+0.06,v+0.74,v+1.08,0.95,5.3,mat="accent")
            s.win(((x,-6.4),(x,7.6)),(v+6.4)/14,1.0,0.12,0.8)
    for u in (-3.4,0,3.4): s.win(((-6.1,7.6),(6.1,7.6)),(u+6.1)/12.2,1.1,1.4,4.2)
    s.win(((-1.8,-7.0),(1.8,-7.0)),0.5,1.5,10.9,12.45,"disc")
    s.win(((-1.8,-7.0),(-1.8,-3.8)),0.5,1.5,10.9,12.45,"disc"); s.win(((1.8,-7.0),(1.8,-3.8)),0.5,1.5,10.9,12.45,"disc")
    s.win(((-1.8,-3.8),(1.8,-3.8)),0.5,1.5,10.9,12.45,"disc")  # fourth clock face
    s.steps(((-4.6,-7.6),(4.6,-7.6)),0.16,w=1.8,top=0.4,n=3); s.steps(((-4.6,-7.6),(4.6,-7.6)),0.84,w=1.8,top=0.4,n=3)
    s.band(-6.1,6.1,-6.4,7.6,0,0.85,mat="trim",off=0.06)  # concrete-block foundation
    s.band(-6.1,6.1,-7.6,7.6,5.55,6.4,mat="trim",off=0.13)
    for u in (-5.8,5.8): s.box(u-0.3,u+0.3,-6.55,-6.25,0,6.4,mat="trim")
    s.box(-0.75,0.75,-7.82,-7.58,0.3,0.82,mat="accent")  # signboard below central window, not overlapping it
    s.band(-1.8,1.8,-7.0,-3.8,12.85,13.2,mat="trim",off=0.14)
    s.rail(((-1.8,-7.0),(1.8,-7.0)),13.2,13.95,n=9); s.rail(((-1.8,-3.8),(-1.8,-7.0)),13.2,13.95,n=9); s.rail(((1.8,-7.0),(1.8,-3.8)),13.2,13.95,n=9); s.rail(((-1.8,-3.8),(1.8,-3.8)),13.2,13.95,n=9)
    for i in range(8):
        a=i*math.pi/4; s.column(1.45*math.cos(a),-5.4+1.45*math.sin(a),13.2,16.0,r=0.19)  # stouter Doric belfry columns
    s.cyl(0,-5.4,1.75,16.0,16.45,mat="trim",seg=8)
    s.cyl(0,-5.4,1.35,16.45,18.5,mat="trim",seg=8)
    for i in range(8):
        a=i*math.pi/4; s.box(1.28*math.cos(a)-0.3,1.28*math.cos(a)+0.3,-5.4+1.28*math.sin(a)-0.09,-5.4+1.28*math.sin(a)+0.09,16.85,18.15,mat="accent")
    s.cone(0,-5.4,1.65,18.5,21.0,mat="roof",seg=8)
    s.box(-0.04,0.04,-5.44,-5.36,21.0,21.95,mat="accent")  # rooster weathervane rod
    s.box(-0.34,0.34,-5.47,-5.33,21.55,21.86,mat="accent")  # rooster body
    s.box(-0.58,-0.34,-5.47,-5.33,21.62,22.02,mat="accent")  # tail
    s.box(0.34,0.5,-5.47,-5.33,21.8,22.05,mat="accent")  # head/comb
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m, gable ridge 10.0m, three-stage tower/clock/arcaded belfry/bellcast pinnacle to 21.5m from photos; Overture height 13.7m within tower.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
