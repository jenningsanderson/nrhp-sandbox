#!/usr/bin/env python3
"""John Woodruff Simpson Memorial Library (100012409), Craftsbury, Orleans County, VT.
Evidence: Nomination Text/Photos PDFs not yet digitized (1-page placeholder, checked 2026-12-30); form inferred and labelled as such.
Evidence: White clapboard former general store (mid-1800s, James Simpson) converted to library 1921 by Jean Walker Simpson; porch with library sign in published photos.
Evidence: Model: 2-story gable-front store block, storefront windows flanking centre door, full-width front porch, side sash rhythm, chimney. Judge should verify against digitized nomination when available.
Match: Chosen 013b90f8 score115 point-in-footprint name-sim 1.00, 18.9x11.8m rectangle; neighbours >32m rejected.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 65 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round applied 2026-12-30 (see README); this clean script
builds only the stage-5 candidate."""
import sys
from pathlib import Path
REF="100012409"; NAME='John Woodruff Simpson Memorial Library'; GERS="013b90f8-b882-4cb8-8458-642a2d479b54"
ANG=65; EAVE=6.4; TOTAL=9.6
WALL=[0.92, 0.9, 0.84]; ROOF=[0.36, 0.35, 0.34]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.33811560000001, 44.639771425)
FOOTPRINTS=[
 {'gersId': '013b90f8-b882-4cb8-8458-642a2d479b54', 'version': 1, 'outline': [[-72.3379768, 44.6397827], [-72.3381907, 44.6398553], [-72.3382544, 44.6397601], [-72.3380405, 44.6396876], [-72.3379768, 44.6397827]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a2b37169a11552c0f6854666e4514640ed139beaa41552c00dd649c7e6514640996ec8f5a51552c09164b1a8e35146404e0e9f74a21552c010d48448e1514640a2b37169a11552c0f6854666e4514640",-72.33811560000001,44.639771425)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-5.9,5.9,-9.4,9.4,0,6.4); s.roof_gable(-5.9,5.9,-9.4,9.4,6.4,9.6,axis="v")
    s.box(-5.9,5.9,-11.2,-9.4,0,0.45,mat="trim")
    s.roof_shed_v(-6.1,6.1,-11.4,-9.3,3.45,3.95,over=0.08)  # sloped porch roof
    # identity / openings
    for u in (-5.4,-3.25,-1.1,1.1,3.25,5.4): s.column(u,-11.0,0.45,3.5,r=0.12)
    # storefront: paired display windows with transoms, centre door+sidelights
    for t in (0.2,0.8):
        W(((-5.9,-9.4),(5.9,-9.4)),(t,),2.5,0.95,2.75)
        W(((-5.9,-9.4),(5.9,-9.4)),(t,),2.5,2.85,3.3)  # transom
    W(((-5.9,-9.4),(5.9,-9.4)),(0.415,0.585),0.45,0.6,2.9)  # sidelights
    s.win(((-5.9,-9.4),(5.9,-9.4)),0.5,1.25,0.45,3.05,"door")
    W(((-5.9,-9.4),(5.9,-9.4)),(0.22,0.5,0.78),1.05,4.3,6.0)  # aligned upper sash
    s.win(((-5.9,-9.4),(5.9,-9.4)),0.5,0.85,7.15,8.35)  # gable sash
    for v in (-7.2,-3.6,0,3.6,7.2):  # regular five-bay side rhythm, both floors
        for uu in (-5.9,5.9):
            seg=((uu,-9.4),(uu,9.4)); tt=(v+9.4)/18.8
            W(seg,(tt,),1.05,1.2,3.0); W(seg,(tt,),1.05,4.3,6.0)
    W(((-5.9,9.4),(5.9,9.4)),(0.24,0.76),1.05,1.2,3.0)
    W(((-5.9,9.4),(5.9,9.4)),(0.24,0.5,0.76),1.05,4.3,6.0)
    s.win(((-5.9,9.4),(5.9,9.4)),0.5,1.1,0.35,2.65,"door")  # rear door
    # materials / refinement
    s.box(-2.6,2.6,-11.28,-11.06,3.02,3.42,mat="trim")  # porch sign, no lettering
    s.chimney(0,5,8.2,10.3,w=0.8,mat="accent")
    s.band(-5.9,5.9,-9.4,9.4,6.05,6.4,mat="trim",off=0.1)
    s.band(-5.9,5.9,-9.4,9.4,0,0.55,mat="trim",off=0.08)  # foundation
    for u in (-5.9,5.9):
        for v in (-9.4,9.4): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,6.4,mat="trim")
    s.steps(((-5.9,-11.2),(5.9,-11.2)),0.5,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.6m inferred for 2-story former general store; no Overture height; nomination not digitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
