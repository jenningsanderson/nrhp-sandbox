#!/usr/bin/env python3
"""Old West Church (73000200), Calais, Washington County, VT.
Evidence: 1823-25 Old West Church, rectangular plan, white clapboards, gable end to road, three-tier steeple at front gable, third tier octagonal with green oval panels, gilded weathervane (nomination description).
Evidence: Three symmetrical main entrances with pilasters and shallow cornice into one-story vestibule; two tiers of small-paned clear windows light meeting room/galleries.
Evidence: Photo viewed: 5-bay side, tall steeple, neighbouring house to east inside merged footprint not modelled.
Match: reassigned-assumptive: db943af6 L-footprint 66.7m from NRHP point is church + neighbouring house merged; church sub-block modelled at west portion; 27m2 and 171m2 candidates rejected as too small/long-thin. Chosen db943af6-0811-410f-ba77-f95d64f38393 score 0.0 dist 66.7m.
Footprint problem: merged footprint, church partition inferred; weak/no score evidence, flagged for judge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -2.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="73000200"; NAME='Old West Church'; GERS="db943af6-0811-410f-ba77-f95d64f38393"
ANG=-2.4; EAVE=6.2; TOTAL=9.4
WALL=[0.94, 0.92, 0.88]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-72.4931826625, 44.3581769125)
FOOTPRINTS=[
 {'gersId': 'db943af6-0811-410f-ba77-f95d64f38393', 'version': 3, 'outline': [[-72.4932295, 44.3582334], [-72.4933939, 44.3582384], [-72.4933983, 44.3581652], [-72.49311, 44.3581564], [-72.4931132, 44.3581026], [-72.4929961, 44.358099], [-72.4929897, 44.3582065], [-72.4932306, 44.3582138], [-72.4932295, 44.3582334]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000009fb7612911f52c0deaa9097da2d4640f02202c4931f52c0ef1582c1da2d4640ba9976d6931f52c05c48765bd82d464028d53e1d8f1f52c0326da411d82d464075ceaa2a8f1f52c069ce554ed62d46408ea3833f8d1f52c07bdd2230d62d4640f3b0ab248d1f52c0795be9b5d92d4640bc181417911f52c0eafc25f3d92d464009fb7612911f52c0deaa9097da2d4640",-72.4931826625,44.3581769125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-17.1,5.9,-2,6.1,0,6.2)
    s.roof_gable(-17.1,5.9,-2,6.1,6.2,9.4,axis='u')
    # stage-2 identity/openings
    W(((-17.1,-2),(5.9,-2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.25,1.0,2.9)
    W(((5.9,6.1),(-17.1,6.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.25,1.0,2.9)
    W(((-17.1,6.1),(-17.1,-2)),[0.167, 0.5, 0.833],1.25,1.0,2.9)
    W(((5.9,-2),(5.9,6.1)),[0.167, 0.5, 0.833],1.25,1.0,2.9)
    W(((-17.1,-2),(5.9,-2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.25,3.8,5.7)
    W(((5.9,6.1),(-17.1,6.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.25,3.8,5.7)
    W(((-17.1,6.1),(-17.1,-2)),[0.167, 0.5, 0.833],1.25,3.8,5.7)
    W(((5.9,-2),(5.9,6.1)),[0.167, 0.5, 0.833],1.25,3.8,5.7)
    for t in (0.25,0.5,0.75): s.win(((5.9,6.1),(5.9,-2)),t,1.38,0.25,3.0,'door')
    s.walls(3.4,5.9,-0.2,4.3,8.7,12.45); BX(3.15,6.15,-0.45,4.55,12.45,12.8,mat='trim')
    s.cyl(4.65,2.05,1.62,12.8,15.7,mat='wall',seg=8); s.cone(4.65,2.05,1.95,15.7,18.7,mat='roof',seg=8)
    s.win(((5.9,4.3),(5.9,-0.2)),0.5,1.25,9.7,11.9,'arch')
    # stage-3 materials/refinement
    s.band(-17.1,5.9,-2,6.1,5.85,6.2,mat='trim',off=0.09); pass  # no chimney documented
    # stage-5 judge fix: tall three-tier steeple (octagonal third tier with
    # oval panels, gilded weathervane), three entrances with pilasters
    for _seg in (((3.4,-0.2),(5.9,-0.2)),((3.4,4.3),(3.4,-0.2)),((5.9,-0.2),(5.9,4.3))):
        s.win(_seg,0.5,1.05,9.7,11.9,'arch')
    BX(3.25,6.05,-0.35,4.45,8.55,8.9,mat='trim')
    for _seg in (((3.1,2.05),(6.2,2.05)),((4.65,0.5),(4.65,3.6))):
        s.win(_seg,0.5,0.95,13.55,15.15,'disc',mat='roof')
    s.cyl(4.65,2.05,0.09,18.55,19.9,mat='accent',seg=6)
    BX(4.05,5.25,1.98,2.12,19.55,19.72,mat='accent')
    BX(5.85,6.45,-1.6,5.7,3.12,3.48,mat='trim')
    for v in (-1.35,0.85,3.25,5.45): BX(5.82,6.18,v-0.17,v+0.17,0,3.12,mat='trim')
    s.steps(((5.9,6.1),(5.9,-2)),0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.4m, steeple to 16.8m from photo proportions; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
