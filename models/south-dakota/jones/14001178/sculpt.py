#!/usr/bin/env python3
"""Murdo State Bank (14001178), South Dakota tranche C. Nomination Section 7 read + photos viewed where digitized (see README); stage-5 fix round; quality pending re-judge. No generic generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ad5472f9-f979-4b30-bf33-e3e1152c52f9', 'version': 4, 'outline': [[-100.713429, 43.889896], [-100.713826, 43.889896], [-100.713826, 43.889819], [-100.713698, 43.889819], [-100.713698, 43.889757], [-100.713429, 43.889757], [-100.713429, 43.889896]]},
]
import math, sys
from pathlib import Path
REF="14001178"; NAME="Murdo State Bank"
GERS="ad5472f9-f979-4b30-bf33-e3e1152c52f9"
ANG=0; EAVE=5.2; TOTAL=6.0
WALL=[0.32, 0.18, 0.13, 1]; ROOF=[0.25, 0.23, 0.22, 1]; ACCENT=[0.18,0.2,0.24,1]; TEXTURE="brick"
ANCHOR=(-100.71365099999998, 43.889824000000004)
WKB="0103000000010000000700000027c11bd2a82d59c0ad6bb41ce8f1454035423f53af2d59c0ad6bb41ce8f1454035423f53af2d59c0022ec896e5f145401e4e603aad2d59c0022ec896e5f145401e4e603aad2d59c08c31b08ee3f1454027c11bd2a82d59c08c31b08ee3f1454027c11bd2a82d59c0ad6bb41ce8f14540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local m rel anchor: L outline x -14.04..17.81, y -7.41..7.96 (east front x=17.81, north side y=7.96)
L=[(17.81,7.96),(-14.04,7.96),(-14.04,-0.55),(-3.77,-0.55),(-3.77,-7.41),(17.81,-7.41)]
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism(L,0,EAVE,mat="wall",cap="roof")  # one-story dark brown brick, flat rubber roof
    s.prism(L,EAVE,TOTAL-0.25,mat="wall")   # parapet, stepped at front in stage 3
    E=((17.81,-7.41),(17.81,7.96))  # east front, three bays
    s.win(E,0.5,1.15,0.1,2.7,"door")
    s.win(E,0.5,1.7,2.85,3.95,"arch")  # fanlight-motif window over door
    for t in (0.18,0.82): s.win(E,t,2.6,1.0,3.9,"rect")  # large fixed pane + 4-pane transom
    N=((17.81,7.96),(-14.04,7.96))  # north elevation, six bays (Section 7)
    for t in (1/12,3/12,5/12,7/12): s.win(N,t,2.2,1.0,3.9,"rect")  # first four identical
    s.win(N,9/12,2.2,1.0,3.9,"rect",mat="wall")  # 5th bay: blank window over vault
    s.win(N,0.876,1.7,1.0,3.9,"rect")  # 6th bay window, east half
    s.win(N,0.956,1.0,0.1,2.5,"door")  # 6th bay door beside window, west half
    s.win(N,0.956,0.9,3.25,3.85,"rect")  # smaller four-pane window above door
    W=((-14.04,7.96),(-14.04,-0.55))
    for t in (0.3,0.75): s.win(W,t,1.5,1.1,3.6,"rect")  # west elevation two windows
    # Brick pilasters (projecting, so centre bay reads recessed) with caps;
    # stepped parapet centre + intermediate step, legible from the street.
    for v in (-7.41,-2.6,2.6,7.96):
        s.box(17.81,18.32,v-0.42,v+0.42,0,EAVE,"wall")
        s.box(17.75,18.42,v-0.55,v+0.55,EAVE-0.6,EAVE-0.25,"wall")  # pilaster cap
    s.box(17.7,18.15,-3.4,3.4,EAVE,TOTAL-0.35,"wall")   # parapet step
    s.box(17.7,18.15,-2.2,2.2,EAVE,TOTAL,"wall")        # stepped parapet centre, front
    # North pilaster rhythm at the six bay divisions, with caps.
    for i in range(7):
        u=17.81-i*(31.85/6)
        s.box(u-0.42,u+0.42,7.96,8.3,0,EAVE,"wall")
        s.box(u-0.55,u+0.55,7.9,8.4,EAVE-0.6,EAVE-0.25,"wall")
    # Arched wood hood with brackets over the fanlight (Section 7): barrel
    # shell projecting east from the arch, annulus face, stepped corbels.
    for i in range(12):
        a0=math.pi*i/12; a1=math.pi*(i+1)/12
        def hp(a,x,r=1.18): return P(s.T(x,r*math.cos(a)),3.08+r*math.sin(a))
        s.B.g.quad("accent",hp(a0,17.85),hp(a1,17.85),hp(a1,18.52),hp(a0,18.52))
        s.B.g.quad("accent",hp(a0,18.52,1.18),hp(a1,18.52,1.18),hp(a1,18.52,0.98),hp(a0,18.52,0.98))
    for v in (-1.02,1.02):  # brackets under hood ends
        s.box(17.81,18.42,v-0.14,v+0.14,2.78,3.12,"accent")
        s.box(17.81,18.2,v-0.14,v+0.14,2.42,2.78,"accent")
    # Courses clipped to the actual L polygon, edge by edge; the south
    # common-wall edge (last L edge) carries no band. No bbox rails.
    for h0,h1,mat,off in ((EAVE-0.55,EAVE-0.32,"accent",0.07),(4.15,4.32,"accent",0.05),(0,0.35,"trim",0.05)):
        for i in range(len(L)):
            if i==4: continue  # south common wall
            s.seg(L[i],L[(i+1)%len(L)],h0,h1,mat,off)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo/nomination-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"wrong-shape",
                "heldReason":'stage-5 fix: bands clipped to L polygon (no floating rails/common-wall band), arched hood+brackets added, north six bays corrected (blank vault bay, window+door side by side); L outline vs rectangular bank/south common wall still unverified, quality pending re-judge'}))
