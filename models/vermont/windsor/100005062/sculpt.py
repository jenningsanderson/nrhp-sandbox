#!/usr/bin/env python3
"""Maple Hill Farm (100005062), Norwich, Windsor County, VT.
Evidence: Nomination PDFs placeholders; substitute web sources 2026-12-30: Wikipedia/Norwich town plan.
Evidence: c.1789 Georgian farmhouse by Peter Olcott, two stories, timber frame, hipped roof, two interior chimneys (town plan says central chimney), mustard-yellow in recent photo description.
Evidence: Three barns (two English c.1789, dairy barn), henhouse, corn crib separate, not modelled.
Match: weak polygon reassigned: eb1c64f5 (222m2) house+ell; 808m2 candidate is merged barns, rejected. Chosen eb1c64f5-a645-4184-b9d4-74d402f097c2 score 30.0 dist 126.0m.
Footprint problem: assumptive within farm polygon, substitute sources; ell inferred from footprint step, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 52.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="100005062"; NAME='Maple Hill Farm'; GERS="eb1c64f5-a645-4184-b9d4-74d402f097c2"
ANG=52.8; EAVE=6.0; TOTAL=8.8
WALL=[0.85, 0.68, 0.3]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.3008949, 43.7353296)
FOOTPRINTS=[
 {'gersId': 'eb1c64f5-a645-4184-b9d4-74d402f097c2', 'version': 2, 'outline': [[-72.3008942, 43.7352938], [-72.3007697, 43.735413], [-72.3008299, 43.7354458], [-72.3009236, 43.7353561], [-72.3009496, 43.7353703], [-72.3010414, 43.7352824], [-72.3009059, 43.7352085], [-72.3008449, 43.7352669], [-72.3008942, 43.7352938]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000009723bfd9411352c0cdf9731b1ede45402d488ecf3f1352c0d106600322de45402c8a0dcc401352c0837d851623de45400e260f55421352c00135102620de4540a26f1cc2421352c090792e9d20de45407eef2543441352c086a9d2bb1dde45401aebd10a421352c0e09ee74f1bde4540c7aaf70a411352c068aacc391dde45409723bfd9411352c0cdf9731b1ede4540",-72.3008949,43.7353296)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11.3,0.9,-7.4,6.2,0,6.0)
    s.roof_hip(-11.3,0.9,-7.4,6.2,6.0,8.8,3.9)
    s.walls(0.9,9.4,-2.4,3.6,0,3.2)
    s.roof_gable(0.9,13.4,-2.4,3.6,3.2,5.0,axis='u')
    # stage-2 identity/openings
    W(((-11.3,-7.4),(0.9,-7.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((0.9,6.2),(-11.3,6.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((-11.3,6.2),(-11.3,-7.4)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((0.9,-7.4),(0.9,6.2)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-11.3,-7.4),(0.9,-7.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.7)
    W(((0.9,6.2),(-11.3,6.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.7)
    W(((-11.3,6.2),(-11.3,-7.4)),[0.167, 0.5, 0.833],1.05,3.9,5.7)
    W(((0.9,-7.4),(0.9,6.2)),[0.167, 0.5, 0.833],1.05,3.9,5.7)
    W(((0.9,-2.4),(13.4,-2.4)),[0.167, 0.5, 0.833],1.05,0.9,2.6)
    W(((13.4,3.6),(0.9,3.6)),[0.167, 0.5, 0.833],1.05,0.9,2.6)
    W(((0.9,3.6),(0.9,-2.4)),[0.25, 0.75],1.05,0.9,2.6)
    W(((13.4,-2.4),(13.4,3.6)),[0.25, 0.75],1.05,0.9,2.6)
    s.win(((-11.3,-7.4),(0.9,-7.4)),0.5,1.25,0.25,2.85,'door')
    s.chimney(-8.2,-0.6,8.2,10.0,w=0.9,mat='roof'); s.chimney(-2.2,-0.6,8.2,10.0,w=0.9,mat='roof')
    s.box(-6.6,-3.4,-8.4,-7.4,2.9,3.15,mat='roof')
    for u in (-6.4,-3.6): s.column(u,-8.2,0,2.9,r=0.1)
    # stage-3 materials/refinement
    s.band(-11.3,0.9,-7.4,6.2,5.6,6.0,mat='trim',off=0.09)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: entrance surround/pilasters (ell shrunk, two chimneys above)
    for u in (-6.15,-4.25): s.box(u-0.16,u+0.16,-7.68,-7.4,0,3.2,mat='trim')
    s.win(((-11.3,-7.4),(0.9,-7.4)),( -5.2+11.3)/12.2,1.1,2.9,3.4,'arch')  # transom
    s.box(-6.85,-3.55,-8.5,-7.4,3.15,3.42,mat='trim')
    tri('trim',(-6.85,-8.45,3.42),(-3.55,-8.45,3.42),(-5.2,-8.45,4.1))
    for u in (-6.4,-3.6): s.column(u,-8.2,0,3.15,r=0.16)
    s.band(0.9,9.4,-2.4,3.6,2.9,3.2,mat='trim',off=0.07)  # subservient ell eave
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/hip 8.8m; Overture height 4.3m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
