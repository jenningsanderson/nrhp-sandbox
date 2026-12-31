#!/usr/bin/env python3
"""Twaddle Mansion (485 W. Fifth St., Reno).
Evidence: c.1905 two-story wood-frame Colonial Revival mansion, narrow clapboard, river-rock foundation, hipped roof small dormers diamond panes, projecting bracketed eaves, curved/wrap porch fluted Ionic posts, pedimented entry cluster, decorative arched parlor window hood, corner pilasters (Section 7; photo southwest elevation).
MATCH: ACCEPT top: score 64.9, 0.1 m, name match, 221 m2.
Frame u at 348 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="83001122"; NAME="Twaddle Mansion"; GERS="4e7b8240-ab46-4d1d-b0b5-a3f41e101869"
ANG=348; EAVE=6.8; TOTAL=9.6
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.4, 0.38, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-119.82094895, 39.530295325000004)
FOOTPRINTS=[
 {'gersId': '4e7b8240-ab46-4d1d-b0b5-a3f41e101869', 'version': 3, 'outline': [[-119.8209099, 39.5302543], [-119.8208661, 39.5302626], [-119.8208677, 39.5302675], [-119.820905, 39.530384], [-119.8209106, 39.530383], [-119.8209169, 39.5304024], [-119.8210647, 39.5303743], [-119.8210258, 39.5302526], [-119.8210184, 39.5302437], [-119.8210057, 39.5302361], [-119.8209883, 39.5302341], [-119.8209083, 39.5302493], [-119.8209099, 39.5302543]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000009c5dadc989f45dc01d88765fdfc343404979f71189f45dc05ea516a5dfc34340ef75ad1889f45dc0db5031cedfc34340dd0720b589f45dc02c29779fe3c3434025fc9ccc89f45dc05cad1397e3c34340f58e09e789f45dc026dcd039e4c343409a99f4528cf45dc0c791184ee3c34340060bccaf8bf45dc03acf3351dfc34340835ac2908bf45dc07c348b06dfc3434018d57d5b8bf45dc04d54cac6dec3434083b982128bf45dc0ac5c03b6dec34340f560f7c289f45dc00b1d8535dfc343409c5dadc989f45dc01d88765fdfc34340",-119.82094895,39.530295325000004)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Shrunk 14x15.5m, wrap porch curved corner + entry pediment cluster, arched parlor hood, corner pilasters, river-rock foundation, pale clapboard/dark glass.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # shrunk to 14x15.5 in 221m2 fp (was 18x18.4); wrap porch, pilasters
    s.box(-7.3,7.3,-8,8,0,.7,mat='accent')  # river-rock foundation
    s.walls(-7,7,-7.75,7.75,.7,6.8); s.roof_hip(-7,7,-7.75,7.75,6.8,9.6,inset=4.2,over=.6)  # projecting bracketed eaves
    s.brackets(((-7,-7.75),(7,-7.75)),6.75,n=12)
    for (u,v) in [(-7,-7.75),(7,-7.75),(-7,7.75),(7,7.75)]: s.box(u-.22,u+.22,v-.22,v+.22,.7,6.8,mat='trim')  # corner pilasters
    for t in (.14,.86):
        W((-7,-7.75),(7,-7.75),[t],1.25,1.4,3.5); W((-7,-7.75),(7,-7.75),[t],1.25,4.6,6.3)
    W((-7,-7.75),(7,-7.75),[.5],1.6,.7,3.5,'door'); W((-7,-7.75),(7,-7.75),[.5],1.25,4.6,6.3)
    W((-7,-7.8),(7,-7.8),[.3],1.7,1.3,3.6,'arch')  # decorative arched parlor window + hood
    s.box(-3.9,-1.7,-8.05,-7.7,3.6,3.85,mat='trim')
    for seg in [((7,-7.75),(7,7.75)),((-7,7.75),(-7,-7.75)),((7,7.75),(-7,7.75))]:
        W(seg[0],seg[1],[.25,.5,.75],1.15,1.4,3.5); W(seg[0],seg[1],[.25,.5,.75],1.15,4.6,6.3)
    # curved/wrap porch, fluted Ionic posts, pedimented entry cluster
    s.box(-7,7,-9.7,-7.75,0,.7,mat='trim'); s.box(7,8.9,-9.7,2,0,.7,mat='trim')
    for u in (-6.5,-3.5,3.5,6.5): s.column(u,-9.4,.7,3.6,.13)
    for v in (-7,-4,-1,1.7): s.column(8.6,v,.7,3.6,.13)
    s.column(8.2,-9.0,.7,3.6,.13)  # curved corner post
    for u in (-1.6,0,1.6): s.column(u,-9.5,.7,3.9,.15)  # entry cluster
    s.roof_shed_v(-7,7,-9.7,-7.75,3.75,4.15,over=.2); s.roof_shed_u(7,8.9,-9.7,2,4.15,3.75,over=.2)
    s.roof_gable(-2.4,2.4,-9.9,-7.6,3.9,5.1,axis='v',over=.2)  # entry pediment
    s.rail(((-7,-9.6),(7,-9.6)),.8,1.65,n=22); s.steps(((-7,-9.7),(7,-9.7)),.5,w=3,top=.7,n=4)
    for u in (-4.5,4.5): s.dormer(u,-7.05,'S',6.3,w=1.0,h=1.15)  # small dormers, diamond panes implied

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8 m, total 9.6 m from Section 7 story count/dimensions + photo proportion; Overture height 6.971795082092285 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 3, 3, 2.5, 2.5],"stage":5}))
if __name__=="__main__":
    main()
