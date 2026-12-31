#!/usr/bin/env python3
"""Elkins Tavern (78000228), Peacham, Caledonia County, VT.
Evidence: 3-story clapboard post-and-beam tavern (1787), gabled roof, low stone foundation, main rectangle five bays wide x two deep (nomination description).
Evidence: West facade central Georgian doorway: full entablature on fluted pilasters, gable pediment, multi-panel door with multi-pane transom; windows cornice-capped with green louvered shutters, graduated by story.
Evidence: North central Federal entry; south 1-story porch; rear 1-story ell + wagon shed; barn across street separate. Photos show five-bay front.
Match: reassigned within NRHP polygon: chosen 5b0a7566 class 'house' 14.3x13.1m; garage/shed polygon footprints rejected (barn across street). NRHP point is polygon centroid, 354.8m away. Chosen 5b0a7566-90ff-45ee-8bf7-0a144971360f score 30.0 dist 354.8m.
Footprint problem: none for chosen footprint; rear ell/porch modelled as projections beyond rectangle
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -39.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="78000228"; NAME='Elkins Tavern'; GERS="5b0a7566-90ff-45ee-8bf7-0a144971360f"
ANG=-39.4; EAVE=8.6; TOTAL=12.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.24, 0.36, 0.26]; TEXTURE="clapboard"
ANCHOR=(-72.15641675, 44.321691799999996)
FOOTPRINTS=[
 {'gersId': '5b0a7566-90ff-45ee-8bf7-0a144971360f', 'version': 2, 'outline': [[-72.1562954, 44.3216965], [-72.1564331, 44.321778], [-72.1565381, 44.3216871], [-72.1564004, 44.3216056], [-72.1562954, 44.3216965]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fae06bbe000a52c06c5ed5592d294640c320faff020a52c04149810530294640fe0461b8040a52c0c505fb0a2d29464034c5d276020a52c0f01a4f5f2a294640fae06bbe000a52c06c5ed5592d294640",-72.15641675,44.321691799999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="accent"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.24)/L
        for t in ts:
            P(seg,t-d,0.42,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.42,h0,h1,mat=mat,off=0.09)
    def P3(p):
        q=s.T(p[0],p[1]); return [q[0],p[2],-q[1]]
    def TRI(pts,mat="trim"): s.B.g.triangle(mat,*[P3(p) for p in pts])
    def QUAD(pts,mat="roof"): s.B.g.quad(mat,*[P3(p) for p in pts])
    # stage-5: dark sash + green shutters, Georgian doorway, real south porch, graduated gables
    s.walls(-7.1,7.1,-6.5,6.5,0,8.6); s.roof_gable(-7.1,7.1,-6.5,6.5,8.6,12.0,axis='u')
    s.box(-7.25,7.25,-6.65,6.65,0,0.45,mat='roof')
    front=((-7.1,-6.5),(7.1,-6.5)); rear=((7.1,6.5),(-7.1,6.5))
    for seg in (front,rear):
        W(seg,[0.1,0.3,0.7,0.9],0.85,1.0,3.05,mat='roof'); SH(seg,[0.1,0.3,0.7,0.9],0.85,1.0,3.05)
        W(seg,[0.1,0.3,0.5,0.7,0.9],0.85,4.05,5.95,mat='roof'); SH(seg,[0.1,0.3,0.5,0.7,0.9],0.85,4.05,5.95)
        W(seg,[0.1,0.3,0.5,0.7,0.9],0.8,7.05,8.35,mat='roof'); SH(seg,[0.1,0.3,0.5,0.7,0.9],0.8,7.05,8.35)
        for t in (0.1,0.3,0.5,0.7,0.9): P(seg,t,1.15,5.97,6.18,mat='trim')  # cornice caps
    for seg in [((-7.1,6.5),(-7.1,-6.5)),((7.1,-6.5),(7.1,6.5))]:  # graduated gable ends
        W(seg,[0.28,0.72],0.85,1.0,3.05,mat='roof'); SH(seg,[0.28,0.72],0.85,1.0,3.05)
        W(seg,[0.28,0.72],0.85,4.05,5.95,mat='roof'); SH(seg,[0.28,0.72],0.85,4.05,5.95)
        W(seg,[0.36,0.64],0.72,7.05,8.3,mat='roof')
        s.win(seg,0.5,0.75,9.3,10.6,mat='roof')
    # Georgian doorway: fluted pilasters, entablature, pediment, transom
    s.win(front,0.5,1.2,0.2,2.95,'door')
    P(front,0.5,1.2,3.0,3.42,mat='roof',off=0.1)                     # multi-pane transom
    for u in (-1.05,1.05):
        s.box(u-0.2,u+0.2,-6.85,-6.45,0,3.75,mat='trim')
        P(front,(u+7.1)/14.2,0.08,0.25,3.6,mat='accent',off=0.16)    # fluting
        s.box(u-0.3,u+0.3,-6.92,-6.42,3.45,3.78,mat='trim')
    s.box(-1.55,1.55,-6.95,-6.4,3.78,4.12,mat='trim')                # entablature
    TRI([(-1.55,-6.93,4.12),(1.55,-6.93,4.12),(0,-6.93,4.95)],mat='trim')
    QUAD([(-1.55,-6.93,4.12),(0,-6.93,4.95),(0,-6.35,4.95),(-1.55,-6.35,4.12)],mat='roof')
    QUAD([(1.55,-6.93,4.12),(1.55,-6.35,4.12),(0,-6.35,4.95),(0,-6.93,4.95)],mat='roof')
    s.steps(front,0.5,w=2.1,top=0.45,n=3)
    s.win(rear,0.5,1.15,0.2,2.9,'door')                              # north Federal entry
    for t in (0.425,0.575): s.win(rear,t,0.4,0.4,2.9,mat='roof')
    # south 1-story porch (rear face in model frame): deck, posts, rail, shed roof
    s.box(-5.6,-0.4,6.5,8.35,0,0.35,mat='trim')
    s.roof_shed_v(-5.7,-0.3,6.45,8.5,3.35,2.95)
    for u in (-5.35,-3.95,-2.55,-1.15,-0.6): s.column(u,8.12,0.35,2.95,r=0.11)
    s.rail(((-5.5,8.22),(-0.5,8.22)),0.4,1.25,n=10)
    # rear ell + wagon shed
    s.box(2.0,7.1,6.5,8.6,0,3.2,mat='wall'); s.roof_shed_v(2.0,7.1,6.5,8.6,3.85,3.15)
    W(((2.0,8.6),(7.1,8.6)),[0.28,0.72],0.9,1.0,2.6,mat='roof')
    s.walls(7.1,10.6,4.6,8.6,0,3.0); s.roof_gable(7.1,10.6,4.6,8.6,3.0,4.9,axis='v')
    s.win(((10.6,4.6),(10.6,8.6)),0.5,2.3,0.15,2.8,'door')           # wagon-shed doors
    for u in (-4.2,4.2): s.chimney(u,0,10.9,13.0,w=1.15,mat='roof')
    s.band(-7.1,7.1,-6.5,6.5,8.25,8.6,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/ridge 12.0m from 3 stories; Overture height 5.8m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
