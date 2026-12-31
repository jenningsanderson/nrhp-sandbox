#!/usr/bin/env python3
"""Fairbanks, Franklin, House (80000329), St. Johnsbury, Caledonia County, VT.
Evidence: 2.5-story 3x4-bay balloon-frame hip-roofed Italian Villa house, asphalt shingles, clapboards, brick foundation, irregular plan: asymmetrical main section, three-story wing, two-level gable barn (nomination description).
Evidence: Decked hip roof, gable dormers with turned finials and semicircular windows, bracketed cornice, roll mouldings, bracketed door/window hoods, bay windows, articulated chimneys with recessed panels.
Evidence: Chosen footprint is a merged 84.7m-long complex (1,194m2) including later inn additions; historic house masses modelled in western/central portion rooted at NRHP point. Photos show villa massing/bays/dormers.
Match: confident identity (point-in-footprint + name 'Fairbanks Inn') but footprint merged/oversize. Chosen 6d4eddc7-d722-43ac-8183-08b05168a101 score 106.2 dist 0.0m.
Footprint problem: merged/oversize: 1,194m2 footprint spans house + inn additions; model is historic main section + 3-story wing + barn portion only, eastern additions not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -5.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="80000329"; NAME='Fairbanks, Franklin, House'; GERS="6d4eddc7-d722-43ac-8183-08b05168a101"
ANG=-5.2; EAVE=7.6; TOTAL=12.2
WALL=[0.88, 0.84, 0.76]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.4, 0.3, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.027373225, 44.4174836125)
FOOTPRINTS=[
 {'gersId': '6d4eddc7-d722-43ac-8183-08b05168a101', 'version': 1, 'outline': [[-72.0277963, 44.4176711], [-72.0279041, 44.4175693], [-72.0274717, 44.4173397], [-72.0268681, 44.4172999], [-72.0268582, 44.4174294], [-72.0269655, 44.4174369], [-72.0269656, 44.4174266], [-72.0272978, 44.4174471], [-72.0272992, 44.4174584], [-72.0273544, 44.4174614], [-72.0273561, 44.4174733], [-72.0274321, 44.4174794], [-72.02748, 44.4175029], [-72.0274877, 44.4174963], [-72.0277222, 44.4176184], [-72.0277126, 44.4176277], [-72.0277963, 44.4176711]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000cadc216ac70152c0ff7d213f76354640283b472ec90152c024a82be9723546403244a918c20152c0466925636b35464090b3fa34b80152c0e28f47156a35464049a8740bb80152c0c8b19a536e354640b32781cdb90152c062d284926e3546407d87eccdb90152c080bd1d3c6e3546402d90453fbf0152c0af2715e86e3546403fcd2445bf0152c062b8df466f354640b559ab2cc00152c0d32b0a606f35464027b6cc33c00152c0023addc36f35464014179172c10152c079e008f76f354640d252793bc20152c01abe2abc70354640b422c55bc20152c0bb59cd8470354640e2975533c60152c09b1a0d8574354640faab110bc60152c0acb310d374354640cadc216ac70152c0ff7d213f76354640",-72.027373225,44.4174836125)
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
    # stage-5: compact asymmetrical villa, arched entry + arcaded loggia + polygonal bays on front
    s.walls(-14.0,-2.0,-7.0,4.0,0,7.6); s.roof_hip(-14.0,-2.0,-7.0,4.0,7.6,10.6,4.2)
    s.box(-10.6,-5.4,-3.6,0.6,10.35,10.75,mat='roof')                # decked hip roof
    s.walls(-2.0,6.0,-6.0,2.0,0,9.2); s.roof_gable(-2.0,6.0,-6.0,2.0,9.2,12.2,axis='u')   # 3-story wing
    s.walls(6.0,14.0,-6.0,1.0,0,6.4); s.roof_gable(6.0,14.0,-6.0,1.0,6.4,9.4,axis='u')    # 2-level barn
    front=((-14.0,-7.0),(-2.0,-7.0))
    W(front,[0.14,0.86],1.05,4.7,7.05); W(front,[0.5],1.1,4.7,7.05,'arch')
    W(((-2.0,4.0),(-14.0,4.0)),[0.18,0.5,0.82],1.05,1.2,3.5); W(((-2.0,4.0),(-14.0,4.0)),[0.18,0.5,0.82],1.05,4.7,7.05)
    W(((-14.0,4.0),(-14.0,-7.0)),[0.3,0.7],1.05,1.2,3.5); W(((-14.0,4.0),(-14.0,-7.0)),[0.3,0.7],1.05,4.7,7.05)
    s.win(front,0.5,1.45,0.25,3.35,'arch')                           # arched entry
    P(front,0.5,1.95,3.4,3.68,mat='trim')
    # polygonal bay window, front left, two stories
    pts=[(-12.6,-7.0),(-11.9,-8.35),(-10.1,-8.35),(-9.4,-7.0)]
    s.prism(pts,0,7.25,mat='wall',cap='roof')
    for h0,h1 in [(1.1,3.5),(4.7,7.05)]:
        W(((-11.9,-8.35),(-10.1,-8.35)),[0.28,0.72],0.68,h0,h1,'arch')
        s.win(((-12.6,-7.0),(-11.9,-8.35)),0.5,0.62,h0,h1,'arch')
        s.win(((-10.1,-8.35),(-9.4,-7.0)),0.5,0.62,h0,h1,'arch')
    P(((-11.9,-8.35),(-10.1,-8.35)),0.5,1.75,3.65,4.45,mat='trim')
    # arcaded loggia porch, front right: arches, chamfered posts, pierced railing
    s.box(-8.6,-2.0,-8.55,-6.95,0,0.4,mat='trim')
    s.box(-8.7,-1.9,-8.65,-6.9,3.85,4.18,mat='roof')
    for u in (-8.35,-6.75,-5.15,-3.55,-2.25):
        s.box(u-0.17,u+0.17,-8.5,-8.16,0.4,3.85,mat='trim')
        s.box(u-0.26,u+0.26,-8.58,-8.08,3.35,3.68,mat='trim')       # bracketed heads
    for u in (-7.55,-5.95,-4.35,-2.9):
        s.win(((u-0.72,-8.42),(u+0.72,-8.42)),0.5,1.3,0.75,3.7,'arch')
    s.rail(((-8.5,-8.5),(-2.1,-8.5)),0.42,1.25,n=18)                # pierced railing
    W(front,[0.68,0.86],1.0,1.2,3.5)
    # wing: varied fenestration, 1-story polygonal bay
    W(((-2.0,-6.0),(6.0,-6.0)),[0.22,0.78],1.05,4.7,7.05); W(((-2.0,-6.0),(6.0,-6.0)),[0.22,0.5,0.78],0.95,7.85,9.0)
    W(((6.0,2.0),(-2.0,2.0)),[0.25,0.75],1.05,1.2,3.5); W(((6.0,2.0),(-2.0,2.0)),[0.25,0.75],1.05,4.7,7.05)
    pts=[(0.6,-6.0),(1.25,-7.25),(3.35,-7.25),(4.0,-6.0)]
    s.prism(pts,0,3.7,mat='wall',cap='roof')
    W(((1.25,-7.25),(3.35,-7.25)),[0.27,0.73],0.72,0.95,3.25,'arch')
    s.win(((0.6,-6.0),(1.25,-7.25)),0.5,0.62,0.95,3.25,'arch')
    s.win(((3.35,-7.25),(4.0,-6.0)),0.5,0.62,0.95,3.25,'arch')
    s.win(((-2.0,-6.0),(6.0,-6.0)),0.06,1.1,0.25,3.1,'door')
    # barn: large doors, sparse windows
    P(((6.0,-6.0),(14.0,-6.0)),0.32,2.7,0.15,3.4,mat='roof',off=0.09); P(((6.0,-6.0),(14.0,-6.0)),0.32,0.14,0.15,3.4,mat='trim',off=0.11)
    W(((6.0,-6.0),(14.0,-6.0)),[0.68,0.9],0.9,1.3,2.9); W(((6.0,-6.0),(14.0,-6.0)),[0.5],0.9,4.5,5.9)
    P(((14.0,-6.0),(14.0,1.0)),0.5,2.4,0.15,3.2,mat='roof',off=0.09)
    P(((14.0,-6.0),(14.0,1.0)),0.5,1.3,4.2,5.8,mat='roof',off=0.09)
    W(((14.0,1.0),(6.0,1.0)),[0.3,0.7],0.9,1.3,2.9)
    # gable dormers with finials + semicircular windows; bracketed cornice; hoods
    for u,v,face in [(-11.0,-6.3,'S'),(-5.0,-6.3,'S'),(2.0,-5.3,'S')]:
        s.dormer(u,v,face,8.15,w=1.25,h=1.55,depth=1.5)
        s.win(((u-0.55,v-0.06),(u+0.55,v-0.06)),0.5,0.72,9.15,9.95,'arch')
        s.column(u,v+0.55,10.15,10.85,r=0.07,mat='trim'); s.cone(u,v+0.55,0.17,10.8,11.25,mat='trim',seg=8)
    s.band(-14.0,-2.0,-7.0,4.0,7.15,7.6,mat='trim',off=0.12)
    s.brackets(((-14.0,-7.05),(-2.0,-7.05)),7.1,n=18)
    s.brackets(((-2.0,-6.05),(6.0,-6.05)),9.15,n=12)
    for t in (0.14,0.86): P(front,t,1.45,7.08,7.32,mat='trim')       # window hoods
    for u,v,h in [(-12.0,-1.5,12.3),(-4.0,-1.5,12.3),(4.5,-2.0,13.4)]:
        s.chimney(u,v,h-2.2,h,w=0.95,mat='accent')
        P(((u-0.48,v-0.5),(u+0.48,v-0.5)),0.5,0.55,h-1.7,h-0.35,mat='trim',off=0.06)  # recessed panel
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/main ridge 10.8m, wing to 12.2m; Overture height 10.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
