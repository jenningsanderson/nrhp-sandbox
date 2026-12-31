#!/usr/bin/env python3
"""Old South Church (100010130), Windsor, Windsor County, VT.
Evidence: Nomination PDFs placeholders; substitute: SAH Archipedia/PTV/UCC profile 2026-12-30.
Evidence: 1798 Asher Benjamin Federal meetinghouse, white clapboard, longitudinal body + advancing entrance pavilion, c.50x80ft plus portico, tower rising c.100ft.
Evidence: Tower: clapboarded cube to arcaded block to open octagonal columnar belfry to blind lantern + inflected dome; 1922 Ionic portico + corner quoins; tall elongated side windows.
Match: confident (named, point-in-footprint, score 115). Chosen f09f0388-f4d1-41fa-8294-ebd1f3b1c485 score 115.0 dist 0.0m.
Footprint problem: substitute sources only; tower stages simplified, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -12.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="100010130"; NAME='Old South Church'; GERS="f09f0388-f4d1-41fa-8294-ebd1f3b1c485"
ANG=-12.7; EAVE=7.2; TOTAL=11.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.38769205555555, 43.47793793333333)
FOOTPRINTS=[
 {'gersId': 'f09f0388-f4d1-41fa-8294-ebd1f3b1c485', 'version': 1, 'outline': [[-72.3875778, 43.4780002], [-72.387875, 43.4780504], [-72.3879131, 43.4779312], [-72.3879218, 43.4779039], [-72.3876234, 43.4778546], [-72.3876141, 43.4778841], [-72.3875712, 43.4778744], [-72.3875445, 43.4779665], [-72.3875876, 43.4779761], [-72.3875778, 43.4780002]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a000000f6e91d13ce1852c0a03d4d1c2fbd4540e7fba9f1d21852c07ceb68c130bd4540298c7791d31852c078de7cd92cbd4540f319f5b5d31852c0c0907af42bbd4540848a60d2ce1852c0209feb562abd4540fbbd5eabce1852c0a263624e2bbd4540c6376ff7cd1852c03dcc03fd2abd4540a94f7287cd1852c0b30a9b012ebd45407395383cce1852c083e222522ebd4540f6e91d13ce1852c0a03d4d1c2fbd4540",-72.38769205555555,43.47793793333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-17.3,7.5,-7.8,8.9,0,7.2)
    s.roof_gable(-17.3,7.5,-7.8,8.9,7.2,11.0,axis='u')
    # stage-2 identity/openings
    W(((-17.3,-7.8),(7.5,-7.8)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.4,5.6)
    W(((7.5,8.9),(-17.3,8.9)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.4,5.6)
    W(((-17.3,8.9),(-17.3,-7.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.4,5.6)
    W(((7.5,-7.8),(7.5,8.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.4,5.6)
    s.win(((7.5,-7.8),(7.5,8.9)),0.5,1.25,0.25,2.85,'door')
    s.box(7.5,11.1,-4.7,5.7,0,9.0,mat='wall')
    s.box(11.1,12.6,-4.7,5.7,7.6,8.0,mat='roof')
    for v in (-4,-2,0,2,4): s.column(12.4,v,0,7.6,r=0.24)
    s.box(7.8,10.8,-2.2,3.2,9.0,14.0,mat='wall'); s.box(8.4,10.2,-1.4,2.4,14.0,17.6,mat='wall')
    for t in (0.3,0.7): s.win(((10.8,-2.2),(10.8,3.2)),t,0.9,10.8,13.4,'arch')
    # stage-3 materials/refinement
    s.band(-17.3,7.5,-7.8,8.9,6.6,7.2,mat='trim',off=0.12)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: Asher Benjamin tower stages + portico pediment/quoins
    for seg in (((10.2,-1.4),(10.2,2.4)),((8.4,2.4),(8.4,-1.4)),
                ((8.4,-1.4),(10.2,-1.4)),((10.2,2.4),(8.4,2.4))):
        for t in (0.3,0.7): s.win(seg,t,0.7,15.0,17.2,'arch')  # arcaded block
    s.cyl(9.3,0.5,1.3,17.6,17.95,mat='trim',seg=8)
    import math as _m
    for k in range(8):  # open octagonal belfry
        a=_m.radians(k*45+22.5); s.column(9.3+1.05*_m.cos(a),0.5+1.05*_m.sin(a),17.95,20.5,r=0.13)
    s.cyl(9.3,0.5,1.32,20.5,20.85,mat='trim',seg=8)
    s.cyl(9.3,0.5,0.78,20.85,22.7,mat='wall',seg=8)  # blind lantern
    for k in range(4):
        a=_m.radians(k*90); s.box(9.3+0.78*_m.cos(a)-0.16,9.3+0.78*_m.cos(a)+0.16,
                                  0.5+0.78*_m.sin(a)-0.16,0.5+0.78*_m.sin(a)+0.16,21.3,22.3,mat='accent')
    s.cone(9.3,0.5,1.08,22.7,24.3,mat='roof',seg=8)  # inflected dome, two pitches
    s.cone(9.3,0.5,0.58,24.3,25.6,mat='roof',seg=8)
    s.cyl(9.3,0.5,0.07,25.6,26.6,mat='trim',seg=8)
    s.box(11.0,12.75,-4.95,5.95,7.85,8.3,mat='trim')  # portico entablature
    tri('trim',(12.7,-4.7,8.3),(12.7,5.7,8.3),(12.7,0.5,10.0))  # pediment
    s.roof_gable(11.1,12.6,-4.7,5.7,8.3,10.0,axis='u',over=0.12)
    for v in (-4.7,5.7):  # corner quoins
        for k in range(8): s.box(7.35,7.75,v-0.28,v+0.28,0.3+k*0.9,0.75+k*0.9,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 11.0m, tower 28.4m (c.100ft documented incl. dome); Overture height 14.0m under-reads steeple.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
