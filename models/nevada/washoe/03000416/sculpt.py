#!/usr/bin/env python3
"""Field Matron's Cottage (03000416), 1995 E. Second St., Reno.
Evidence read/viewed: Stewart-vernacular rubble stone cottage 1.5-story, jerkin-head gable composition shingles wide eaves knee braces front gable, wood-shingle gable ends, two stone chimneys west+north walls tooth caps, shallow full-length front porch concrete/stone no railing 4 steps, casements deep sills, rear T-111 addition. Photo1 stone cottage jerkin roof, porch left.
MATCH: Top 3a50c646 score24.0 dist16.0m area143m2 assumptive <=25m, name Reno Sparks Cultural Resource Program.
Frame: u at 90deg from east, u -8..8m, v -4.6..4.6m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.78648599166667, 39.527801141666664), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.20); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="03000416"; NAME="Field Matron's Cottage"; GERS="3a50c646-1a88-4ee4-bee0-70a14094ec66"
ANG=90; EAVE=3.6; TOTAL=6.4
U0,U1,V0,V1=-8,8,-4.6,4.6
WALL=[0.58, 0.5, 0.4, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.66, 0.57, 0.46, 1]; TEXTURE="stone"
ANCHOR=(-119.78648599166667,39.527801141666664)
FOOTPRINTS=[
 {'gersId': '3a50c646-1a88-4ee4-bee0-70a14094ec66', 'version': 3, 'outline': [[-119.7864197, 39.5277174], [-119.7864205, 39.5278262], [-119.7864244, 39.5278261], [-119.7864247, 39.5278687], [-119.7865127, 39.5278683], [-119.7865124, 39.5278265], [-119.7865144, 39.527826], [-119.7865143, 39.5278162], [-119.7865298, 39.5278162], [-119.7865293, 39.5277525], [-119.786515, 39.5277526], [-119.7865147, 39.527717], [-119.7864197, 39.5277174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000871b4bb354f25dc0dc43673e8cc34340db19a6b654f25dc0697c15cf8fc34340b1b101c754f25dc0d4bc3ece8fc3434010d143c854f25dc0808a993391c34340e0185d3956f25dc02d8c3e3091c3434081f91a3856f25dc028bb99d18fc3434051757e4056f25dc03ffd67cd8fc343408615134056f25dc045a6327b8fc343401515168156f25dc045a6327b8fc343402136fd7e56f25dc0edf0d7648dc343400fb4024356f25dc082b0ae658dc34340b094c04156f25dc089450c3b8cc34340871b4bb354f25dc0dc43673e8cc34340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    # jerkin head: main gable clipped at both ends by lower hip caps
    s.roof_gable(U0+1.5,U1-1.5,V0,V1,EAVE,TOTAL,axis='u',over=.6,gable='roof')
    s.roof_hip(U0,U0+3.0,V0,V1,EAVE,TOTAL-1.05,1.5,over=.55); s.roof_hip(U1-3.0,U1,V0,V1,EAVE,TOTAL-1.05,1.5,over=.55)
    for h,w in ((4.15,7.4),(4.9,5.2)):
        s.box(U0-.07,U0+.07,-w/2,w/2,h,h+.1,mat='trim'); s.box(U1-.07,U1+.07,-w/2,w/2,h,h+.1,mat='trim')
    s.box(U0,U1,V1,V1+1.7,0,.45,mat='accent')
    s.roof_shed_v(U0,U1,V1-.2,V1+1.9,3.35,2.95,over=.2)
    for u in (-7,-3.5,0,3.5,7): s.column(u,V1+1.55,.45,2.95,.09)
    for t in (.16,.34,.66,.84): s.win(F,t,1.15,1.15,2.75)
    s.win(F,.5,1.1,.45,2.7,'door'); s.steps(F,.5,w=1.8,top=.45,n=4)
    for t in (.25,.5,.75): s.win(Bk,t,1.05,1.15,2.7)
    for seg in (Lf,Rt): s.win(seg,.5,.95,1.4,2.8); s.win(seg,.5,.7,4.3,5.4)
    s.chimney(-6.5,V0-.3,2.5,6.55,.85,mat='accent'); s.chimney(U0-.3,1.5,2.5,6.55,.85,mat='accent')
    for cx,cy in ((-6.5,V0-.3),(U0-.3,1.5)):
        for dx in (-.28,0,.28): s.box(cx+dx-.09,cx+dx+.09,cy-.3,cy+.3,6.55,6.85,mat='accent')
    s.brackets(((U0,V1+.75),(U1,V1+.75)),3.55,n=9)
    for u in (-7,-3.5,0,3.5,7):  # knee braces, post to porch roof
        s.B.poly(s.T(u,V1+1.55),s.T(u+1.0,V1+1.55),.5,1.0,
                 [(-.5,2.2),(-.36,2.2),(.5,2.95),(.36,2.95)],"trim",0.05)
    for u in (-5.44,-2.56,2.56,5.44): s.box(u-.68,u+.68,V1,V1+.2,1.0,1.14,mat='trim')
    s.walls(-6.2,-1.2,V0-1.9,V0,0,2.7,mat='trim'); s.roof_shed_v(-6.2,-1.2,V0-1.9,V0,2.55,3.05,over=.18)
    s.win(((-6.2,V0-1.9),(-1.2,V0-1.9)),.5,.95,1.15,2.35)  # rear T-111 addition
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.6m/total 6.4m from nomination form, photo proportion and Overture height 2.6267943382263184.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.20)"}))
if __name__=="__main__":
    main()
