#!/usr/bin/env python3
"""Wilder, John, House (83004231), Weston, Windsor County, VT.
Evidence: Federal 2.5-story brick house slate gable perpendicular road, semielliptical relieving arches windows/doors (Section 7).
Evidence: Broad five-bay south gable front central entrance fanlight + curvilinear sidelights, blind quadrant panels, 1827 date niche, full pediment brick tympanum sash pair.
Evidence: Wood clapboard gable wings rear corners; carriage barn north separate. Photos viewed.
Match: confident-ish (nearest 0.3m, score 39.7). Chosen b8313b64-6f9d-4143-8e8a-76f36bea132a score 39.7 dist 0.3m.
Footprint problem: footprint main block only; rear wings excluded, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 73.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="83004231"; NAME='Wilder, John, House'; GERS="b8313b64-6f9d-4143-8e8a-76f36bea132a"
ANG=73.3; EAVE=7.2; TOTAL=10.6
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.794974075, 43.29222875)
FOOTPRINTS=[
 {'gersId': 'b8313b64-6f9d-4143-8e8a-76f36bea132a', 'version': 2, 'outline': [[-72.7950686, 43.2921739], [-72.7949362, 43.2921452], [-72.7948796, 43.2922836], [-72.7950119, 43.2923123], [-72.7950686, 43.2921739]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e5c46867e23252c0559f50f465a54540045a153ce03252c079d78f0365a545407c90af4edf3252c01d948b8c69a54540939b9779e13252c0f95b4c7d6aa54540e5c46867e23252c0559f50f465a54540",-72.794974075,43.29222875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-8.0,8.0,-5.6,5.6,0,7.2)
    s.roof_gable(-8.0,8.0,-5.6,5.6,7.2,10.6,axis='v')
    # openings / identity features
    W(((-8.0,-5.6),(8.0,-5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((8.0,5.6),(-8.0,5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((-8.0,5.6),(-8.0,-5.6)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((8.0,-5.6),(8.0,5.6)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-8.0,-5.6),(8.0,-5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.8)
    W(((8.0,5.6),(-8.0,5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.8)
    W(((-8.0,5.6),(-8.0,-5.6)),[0.167, 0.5, 0.833],1.05,4.2,6.8)
    W(((8.0,-5.6),(8.0,5.6)),[0.167, 0.5, 0.833],1.05,4.2,6.8)
    s.win(((-8.0,-5.6),(8.0,-5.6)),0.5,1.25,0.25,2.85,'door')
    for v in (-3.6,3.6): s.chimney(0,v,9.7,11.7,w=0.85,mat='wall')
    s.win(((-8.0,-5.6),(8.0,-5.6)),0.5,1.8,0.3,3.8,'arch')
    # materials / refinement
    s.band(-8.0,8.0,-5.6,5.6,6.7,7.2,mat='trim',off=0.1)

    # stage-5 fix: ridge chimneys (above), five-bay front detail, rear wings
    s.win(((-8.0,-5.64),(8.0,-5.64)),0.5,1.45,2.9,3.85,'arch')
    for du in (-1.55,1.55):
        s.win(((-8.0,-5.64),(8.0,-5.64)),0.5+du/16.0,0.44,0.45,2.8)
        s.box(du-0.42,du+0.42,-5.78,-5.58,3.15,4.05,mat='trim')
    for u in (-6.4,-3.2,3.2,6.4):
        s.win(((-8.0,-5.64),(8.0,-5.64)),(u+8.0)/16.0,1.45,3.25,3.85,'arch')
        s.win(((-8.0,-5.64),(8.0,-5.64)),(u+8.0)/16.0,1.45,6.85,7.3,'arch')
    s.box(-0.55,0.55,-5.82,-5.6,4.35,5.25,mat='trim')
    s.win(((-8.0,-5.86),(8.0,-5.86)),0.5,0.7,4.5,5.1,'disc')
    for du in (-0.85,0.85):
        s.win(((-8.0,-5.64),(8.0,-5.64)),0.5+du/16.0,0.82,7.85,9.55)
    for u0,u1 in ((-8.0,-4.2),(4.2,8.0)):
        s.walls(u0,u1,5.6,9.4,0,4.6,mat='trim')
        s.roof_gable(u0,u1,5.6,9.4,4.6,6.9,axis='v',gable='trim')
        for t in (0.3,0.7):
            s.win(((u0,9.42),(u1,9.42)),t,0.9,1.0,2.9)
        s.win(((u0,9.42),(u1,9.42)),0.5,0.85,3.8,5.2)
    s.band(-8.0,8.0,-5.6,5.6,0,0.6,mat='roof',off=0.09)
    s.steps(((-2.0,-5.85),(2.0,-5.85)),0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.6m; Overture height 11.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
