#!/usr/bin/env python3
"""Myers, Socrates A., House (77000468), 300 Hall St., Salmon, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Two-story brick-veneer farmhouse, handmade brick, steep gabled roof, curving veranda surrounding facade/side, segmental arches first story, ornamented gables, 1937 wood rear dairy addition. Photo front from southwest, cross-gable, wraparound porch slender columns.
MATCH: Chosen e6fc1787: irregular 168.5 m2 outline (19.3x11.8 m) 33.9 m from NRHP point is the only candidate sized/shaped for the two-story farmhouse + curving veranda + rear dairy addition; top candidates e3056ec7 (20.8 m2 shed, 15.3 m), 2a3640ec (97.7 m2, 20.5 m) and 76af0b49 (69.8 m2, 24.4 m) are too small for the documented house, and 4db354fc (662.2 m2, 36.7 m) is an oversize merged/commercial outline to the south. Front SW (+v), veranda/rear-addition massing kept, W/D refit to outline. Assumptive flagged. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `e6fc1787-bd95-4337-8536-ab720a519fb8` v2, score 6.1, dist 33.9 m, area 168.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.893979962, 45.178856675), never the NRHP point.
Frame: u width 11.8m at 155deg, v depth 19.2m, front facade at +v; model centre offset OU=-0.5 OV=-1.0 within footprint envelope.
Anchor = footprint ring vertex-mean (-113.893979962, 45.178856675), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000468"; NAME="Myers, Socrates A., House"; GERS="e6fc1787-bd95-4337-8536-ab720a519fb8"
ANG=155; EAVE=6.2; TOTAL=9.0; W=11.8; D=19.2
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-113.893979962,45.178856675)
FOOTPRINTS=[
 {'gersId': 'e6fc1787-bd95-4337-8536-ab720a519fb8', 'version': 2, 'outline': [[-113.8939117, 45.1788226], [-113.8938484, 45.1789193], [-113.893959, 45.1789553], [-113.8940202, 45.1788617], [-113.8940468, 45.1788704], [-113.8940886, 45.1788065], [-113.8940024, 45.1787784], [-113.8939626, 45.1788392], [-113.8939117, 45.1788226]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c1406bd935795cc09164b1a8e39646403e65ebcf34795cc0c50fdfd3e6964640c03dcf9f36795cc01279dc01e8964640a83d80a037795cc0e400b0f0e4964640fbc5111038795cc0791cab39e59646407e2e64bf38795cc0f7e7a221e3964640eaa2d75537795cc0989dea35e296464037b6e8ae36795cc0149ff133e4964640c1406bd935795cc09164b1a8e3964640",-113.893979962,45.178856675)
T,_th=uv_transform(ANG)
OU=-0.5; OV=-1.0  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: TWIN projecting front gables (photo), dark glazing, denser side bays.
    s.walls(-4.7,4.7,-5.0,5.2,0,EAVE)
    s.roof_gable(-4.7,4.7,-5.0,5.2,EAVE,TOTAL,axis='u',over=0.35)
    for a,b in ((-4.7,-0.9),(0.9,4.7)):  # twin front cross-gable bays, centre recess
        s.walls(a,b,5.2,6.5,0,EAVE)
        s.roof_gable(a,b,5.2,6.5,EAVE,TOTAL-0.15,axis='v',over=0.3)
        s.box(a-0.15,b+0.15,6.5,6.68,EAVE-0.5,EAVE-0.18,mat='trim')
        s.win(((a,6.5),(b,6.5)),0.5,0.8,EAVE+0.45,EAVE+1.85,'arch',mat='roof')
        s.cone((a+b)/2,6.45,0.14,TOTAL-0.25,TOTAL+0.35,mat='trim')
    s.walls(-3.8,3.8,-8.6,-5.0,0,3.0,mat='trim')  # 1937 wood rear dairy addition
    s.roof_shed_v(-3.8,3.8,-8.6,-5.0,3.0,3.65,over=0.2)
    arc=[(-5.85,-1.5),(-5.9,1.5),(-5.75,4.2),(-5.15,6.3),(-3.9,7.5),(-1.8,7.85),(0.6,7.85),(3.0,7.7),(4.9,7.05),(5.55,5.6)]
    inner=[(5.0,5.2),(-4.7,5.2),(-4.7,-1.5)]
    s.prism(arc+inner,2.92,3.15,mat='roof',cap='roof')  # curving veranda
    for u,v in arc[1:-1]: s.column(u,v,0,2.92,0.085)
    s.prism(arc+inner,0,0.22,mat='accent',cap='accent')
    lf=((-4.7,-5.0),(-4.7,5.2)); rt=((4.7,5.2),(4.7,-5.0)); bk=((4.7,-5.0),(-4.7,-5.0))
    for a,b in ((-4.7,-0.9),(0.9,4.7)):
        seg=((a,6.5),(b,6.5))
        for t in (0.27,0.73):
            s.win(seg,t,1.0,1.0,2.9,'arch',mat='roof'); s.win(seg,t,0.95,3.95,5.75,mat='roof')
    fr=((-0.9,5.2),(0.9,5.2))
    s.win(fr,0.5,1.15,0.22,2.75,'door'); s.win(fr,0.5,0.9,3.95,5.75,mat='roof')
    for seg in (lf,rt):
        for t in (0.14,0.38,0.62,0.86):
            s.win(seg,t,0.95,1.0,2.9,'arch',mat='roof'); s.win(seg,t,0.9,3.95,5.75,mat='roof')
    for t in (0.3,0.7):
        s.win(bk,t,0.9,3.95,5.75,mat='roof'); s.win(bk,t,0.9,1.0,2.9,'arch',mat='roof')
    s.band(-4.7,4.7,-5.0,5.2,0,0.55,mat='accent',off=0.05)
    s.chimney(1.8,0.1,TOTAL-1.7,TOTAL+0.5,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
