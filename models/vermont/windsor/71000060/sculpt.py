#!/usr/bin/env python3
"""Windsor House (71000060), Windsor, Windsor County, VT.
Evidence: Brick hotel, rectangular main block, five-bay east front, load-bearing masonry, asphalt main roof/slate ell roof (Section 7).
Evidence: Prominent entrance portico: colonnade of six Doric columns, partially enclosed second-floor balcony, narrow entablature, front gable with wood fanlight at apex.
Evidence: Wooden porch south side of ell; dormers added, shutters removed. Photos viewed.
Match: confident (point-in-footprint, score 90). Chosen 60153881-121d-4d33-bd45-701a5d1869f1 score 90.0 dist 0.0m.
Footprint problem: footprint merges main+ell; portico modelled projecting east, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="71000060"; NAME='Windsor House'; GERS="60153881-121d-4d33-bd45-701a5d1869f1"
ANG=0.0; EAVE=7.0; TOTAL=10.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-72.38593210833334, 43.48232958333333)
FOOTPRINTS=[
 {'gersId': '60153881-121d-4d33-bd45-701a5d1869f1', 'version': 1, 'outline': [[-72.3859211, 43.4823108], [-72.3859211, 43.4823278], [-72.3857601, 43.4823278], [-72.3857601, 43.4824568], [-72.3859771, 43.4824568], [-72.3859771, 43.482312], [-72.3859801, 43.482312], [-72.3859801, 43.48233], [-72.3860172, 43.4823301], [-72.3860174, 43.4822401], [-72.385937, 43.48224], [-72.3859369, 43.4823108], [-72.3859211, 43.4823108]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d00000087d569eeb21852c0f9403c5cbcbd454087d569eeb21852c0cf79d7eabcbd45408266214bb01852c0cf79d7eabcbd45408266214bb01852c0cdddf824c1bd454051604bd9b31852c0cdddf824c1bd454051604bd9b31852c0f33b4d66bcbd4540099ae0e5b31852c0f33b4d66bcbd4540099ae0e5b31852c099f04bfdbcbd4540626c7c81b41852c02eb022febcbd4540f72b5382b41852c0ee28290bbabd45403f541a31b31852c05969520ababd454075f4ae30b31852c0f9403c5cbcbd454087d569eeb21852c0f9403c5cbcbd4540",-72.38593210833334,43.48232958333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-3.6,13.9,-1.9,14.1,0,7.0)
    s.roof_gable(-3.6,13.9,-1.9,14.1,7.0,10.2,axis='u')
    s.walls(-6.9,0.9,-9.9,-0.2,0,5.6)
    s.roof_gable(-6.9,0.9,-9.9,-0.2,5.6,8.0,axis='v')
    # stage-2 identity/openings
    W(((-3.6,-1.9),(13.9,-1.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((13.9,14.1),(-3.6,14.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((-3.6,14.1),(-3.6,-1.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((13.9,-1.9),(13.9,14.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-3.6,-1.9),(13.9,-1.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.6)
    W(((13.9,14.1),(-3.6,14.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.6)
    W(((-3.6,14.1),(-3.6,-1.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.6)
    W(((13.9,-1.9),(13.9,14.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.6)
    W(((-6.9,-9.9),(0.9,-9.9)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((0.9,-0.2),(-6.9,-0.2)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-6.9,-0.2),(-6.9,-9.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((0.9,-9.9),(0.9,-0.2)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-6.9,-9.9),(0.9,-9.9)),[0.167, 0.5, 0.833],1.05,3.8,5.4)
    W(((0.9,-0.2),(-6.9,-0.2)),[0.167, 0.5, 0.833],1.05,3.8,5.4)
    W(((-6.9,-0.2),(-6.9,-9.9)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,5.4)
    W(((0.9,-9.9),(0.9,-0.2)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,5.4)
    s.win(((13.9,-1.9),(13.9,14.1)),0.5,1.25,0.25,2.85,'door')
    s.box(13.9,16.4,-1.9,14.1,6.8,7.2,mat='roof')
    for v in (0,3,6,9,12,14): s.column(16.1,v,0,6.8,r=0.26)
    s.box(13.9,16.4,-1.9,14.1,3.4,3.65,mat='trim')
    # stage-3 materials/refinement
    s.band(-3.6,13.9,-1.9,14.1,6.4,7.0,mat='trim',off=0.1); s.chimney(5,6,9.6,11.2,w=0.8,mat='wall')
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: portico roof/pediment/fanlight; ell porch; dormers on roof slopes
    s.box(13.9,16.7,-2.15,14.35,7.2,7.62,mat='trim')  # entablature
    tri('trim',(16.62,-1.9,7.62),(16.62,14.1,7.62),(16.62,6.1,9.7))  # front pediment
    s.roof_gable(13.9,16.55,-1.9,14.1,7.62,9.7,axis='u',over=0.12)
    s.win(((16.65,3.1),(16.65,9.1)),0.5,1.5,7.85,9.15,'arch')  # fanlight at apex
    for v in (0,3,6,9,12,14):
        s.box(15.82,16.4,v-0.34,v+0.34,6.55,7.2,mat='trim')  # Doric capitals
        s.box(15.85,16.37,v-0.3,v+0.3,0,0.5,mat='trim')
    s.box(-6.9,0.9,-11.3,-9.9,3.0,3.3,mat='roof')  # ell south porch
    for u in (-6.4,-3,0.4): s.column(u,-11.1,0,3.0,r=0.12)
    s.rail(((-6.6,-11.1),(0.6,-11.1)),0,0.95,n=12)
    for u in (0,5,10): s.dormer(u,-1.35,'S',7.7,w=1.15,h=1.35,depth=1.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.2m; Overture height 9.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
