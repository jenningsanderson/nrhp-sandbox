#!/usr/bin/env python3
"""St. Mary's Episcopal Church (100008600), Portsmouth, Newport County, RI.
Evidence: 1847-49 Richard Upjohn Gothic Revival fieldstone church (Portsmouth, not Newport 08000153); nave 'about 76 feet long and about 33 feet wide', chancel 'about 20 feet square' east, south entry ell 14x11ft second bay from west, west buttressed projection 15x5ft rising to bell cote, steep slate front-gable roofs, brownstone trim/crosses, angled corner buttresses, four pointed-arch stained windows each nave side, large east chancel window, sacristy north of chancel, two stone chimneys north.
Match: ZERO candidates at NRHP parcel point. Rematch at published 41.5472,-71.2611/place 41.546843,-71.26155: reassigned provisional to 544a14f4 v4 area321m2, 29.0x10.9m rectangle matching nave+chancel 96x33ft; larger 94ec12d8 863m2 merged complex rejected.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -20 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials, stage-5 judge fixes, stage-7 re-judge fixes (candidate)."""
import json, sys
from pathlib import Path
REF="100008600"; NAME="St. Mary's Episcopal Church"; GERS="544a14f4-24bd-47bb-ad8e-de93336ff157"
ANG=-20; EAVE=5.2; TOTAL=12.6
WALL=[0.54,0.50,0.45]; ROOF=[0.30,0.34,0.38]; ACCENT=[0.22,0.29,0.37]; TRIM=[0.55,0.40,0.31]; TEXTURE="stone"
ANCHOR=(-71.26111565, 41.54720875)
FOOTPRINTS=[
 {'gersId': '544a14f4-24bd-47bb-ad8e-de93336ff157', 'version': 4, 'outline': [[-71.2612562, 41.5473003], [-71.261302, 41.5472077], [-71.2609751, 41.5471172], [-71.2609293, 41.5472098], [-71.2612562, 41.5473003]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform, P,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000500000025b8ec6bb8d051c0a6cbacef0dc644404818062cb9d051c048cfe3e60ac6444080e4e7d0b3d051c0208ab8ef07c644405d84ce10b3d051c07d8681f80ac6444025b8ec6bb8d051c0a6cbacef0dc64440",-71.26111565,41.54720875)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u east to chancel, v north
    s.walls(-14.5,8.7,-5,5,0,5.2); s.roof_gable(-14.5,8.7,-5,5,5.2,10.4,axis="u",over=0.3)
    s.walls(8.7,14.7,-3,3,0,4.6); s.roof_gable(8.7,14.7,-3,3,4.6,8.6,axis="u",over=0.3)
    s.walls(8.7,14.7,3,5.4,0,3.1); s.roof_shed_v(8.7,14.7,3,5.4,3.9,3.1)
    s.walls(-9.5,-5.2,-8.4,-5,0,3.4); s.roof_gable(-9.5,-5.2,-8.4,-5,3.4,5.6,axis="v",over=0.25)
    s.walls(-16,-14.5,-2.3,2.3,0,8.8); s.roof_gable(-16,-14.5,-2.3,2.3,8.8,10.6,axis="u",over=0.2)  # cote gable faces west
    # ==IDENT==
    for u in (-12,-2,3,7): s.win(((-14.5,-5),(8.7,-5)),(u+14.5)/23.2,1.35,1.6,4.7,"gothic")
    for u in (-11,-6,0,5.5): s.win(((8.7,5),(-14.5,5)),(8.7-u)/23.2,1.35,1.6,4.7,"gothic")  # north rhythm independent of south entry
    # real sloped buttresses delineating nave bays: deep base, vertical outer
    # face, long brownstone weathering slope up to the eave
    for u in (-14.2,-7.2,0.5,5.2,8.4):
        for sgn in (-1,1):
            prof=[(sgn*5.0,0.0),(sgn*6.0,0.0),(sgn*6.0,2.35),(sgn*5.08,4.95)]
            for uu in (u-0.46,u+0.46):  # side cheeks
                for i in (1,2):
                    s.B.g.triangle("wall",P(s.T(uu,prof[0][0]),prof[0][1]),
                                   P(s.T(uu,prof[i][0]),prof[i][1]),P(s.T(uu,prof[i+1][0]),prof[i+1][1]))
            s.seg((u-0.46,sgn*6.0),(u+0.46,sgn*6.0),0,2.35,"wall")  # outer face
            s.B.roof_quad("trim",(s.T(u-0.5,sgn*6.04),2.35),(s.T(u+0.5,sgn*6.04),2.35),
                          (s.T(u+0.5,sgn*5.02),5.02),(s.T(u-0.5,sgn*5.02),5.02))  # sloped weathering
            s.box(u-0.52,u+0.52,min(sgn*5.0,sgn*6.06),max(sgn*5.0,sgn*6.06),0,0.55,mat="trim")  # plinth
    # angled (diagonal) corner buttresses, nave west/east corners
    for cu,du in ((-14.5,-1),(8.7,1)):
        for sgn in (-1,1):
            s.prism([(cu,sgn*4.4),(cu+du*1.05,sgn*5.15),(cu+du*0.75,sgn*5.95),(cu-du*0.1,sgn*5.55)],0,3.1,cap="trim")
            s.prism([(cu,sgn*4.55),(cu+du*0.8,sgn*5.1),(cu+du*0.55,sgn*5.7),(cu-du*0.05,sgn*5.4)],3.1,4.75,cap="trim")
    s.win(((-9.5,-8.4),(-5.2,-8.4)),0.5,1.6,0.4,3.2,"gothic"); s.steps(((-9.5,-8.4),(-5.2,-8.4)),0.5,w=2.0,top=0.5,n=2)
    s.win(((14.7,-3),(14.7,3)),0.5,1.9,1.5,5.8,"gothic")
    s.win(((8.7,-3),(14.7,-3)),0.5,1.1,1.7,4.2,"gothic")
    # west buttressed bell-cote: door at base, ONE bell opening, cross finial
    for sgn in (-1,1):
        s.box(-16.75,-15.9,sgn*2.3-0.5,sgn*2.3+0.5,0,2.6,mat="wall")
        s.box(-16.5,-15.9,sgn*2.3-0.42,sgn*2.3+0.42,2.6,5.2,mat="wall")
        s.box(-16.35,-15.9,sgn*2.3-0.36,sgn*2.3+0.36,5.2,7.6,mat="wall")
    s.win(((-16,2.3),(-16,-2.3)),0.5,1.5,0.3,3.4,"gothic",mat="roof")
    s.box(-16.22,-15.95,-0.85,0.85,5.95,8.65,mat="trim")  # cote opening surround
    s.win(((-16.24,2.3),(-16.24,-2.3)),0.5,1.2,6.1,8.5,"gothic",mat="accent")
    s.cyl(-16.12,0,0.32,6.55,7.4,mat="trim",seg=10); s.cone(-16.12,0,0.42,7.4,7.8,mat="trim",seg=10)  # bell in opening
    s.box(-16.3,-16.0,-0.13,0.13,10.7,12.0,mat="trim"); s.box(-16.3,-16.0,-0.55,0.55,11.35,11.62,mat="trim")
    s.win(((8.7,5.4),(14.7,5.4)),0.5,1.0,1.4,2.7,"gothic"); s.win(((-9.5,-5),(-9.5,-8.4)),0.5,0.95,1.5,3.0,"gothic")
    for v in (-3.8,3.8): s.win(((-14.5,5),(-14.5,-5)),(5-v)/10,0.95,1.8,4.6,"gothic")
    for u in (-6,4): s.chimney(u,4.4,5,9.3,w=1.0,mat="wall")
    s.box(8.55,8.85,-0.15,0.15,10.3,11.6,mat="trim"); s.box(8.55,8.85,-0.6,0.6,11.0,11.3,mat="trim")
    s.box(14.55,14.85,-0.15,0.15,8.5,9.7,mat="trim")
    # ==MAT==
    s.band(-14.5,8.7,-5,5,0,0.6,mat="trim",off=0.14)
    s.band(8.7,14.7,-3,3,0,0.6,mat="trim",off=0.14)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/total 12.6m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=5,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
