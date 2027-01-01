#!/usr/bin/env python3
"""Lincoln, John J., House (N of US 52, Elkhorn).
Evidence: 1899 coal operator house, roughly L plan, coursed rough stone foundation, clapboard walls (wood shingles one west gable), original copper roof, intersecting multigabled roofline with four distinct half-timbered gables, center north entrance behind hipped wrap-around porch across facade and part east side with flat-arched spans and balustrade, two-story east gabled extension, glass-enclosed rear east room, narrow rear elevator shaft, second-story rear sleeping porch, west segmental bay, craftsman stone fireplace/chimney. Section 7 + Photos viewed (pale clapboard, steep intersecting gables, porch). Contributing rear I-house not modelled.
MATCH: Top candidate score 36.7, dist 3.3 m, 365.6 m2 oversize incl. porch/extensions. Accepted, flagged partial/merged.
Frame u at -39 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="92000900"; NAME='Lincoln, John J., House'; GERS="db839708-01f8-48e1-b4d7-d67096085e4e"
ANG=-39; EAVE=7.0; TOTAL=10.8
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.35, 0.55, 0.48, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-81.4123948375, 37.3853462)
FOOTPRINTS=[
 {'gersId': 'db839708-01f8-48e1-b4d7-d67096085e4e', 'version': 1, 'outline': [[-81.4122718, 37.38546], [-81.4125074, 37.3854324], [-81.4124948, 37.3853648], [-81.4124468, 37.3853705], [-81.4124357, 37.3853109], [-81.4123895, 37.3853164], [-81.412377, 37.385249], [-81.4122357, 37.3852656], [-81.4122718, 37.38546]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("01030000000100000009000000098442a9625a54c045f5d6c056b14240e9167085665a54c0ce6850d955b1424049f19650665a54c0c9833ea253b14240c0554387655a54c0ed2b0fd253b14240fcccb458655a54c06b2519de51b14240afeded96645a54c0654e3c0c52b14240d9278062645a54c08ae8d7d64fb14240986fd811625a54c00c23186250b14240098442a9625a54c045f5d6c056b14240",-81.4123948375,37.3853462)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)

    s.box(-9,9,-7,7,0,0.9,mat='trim')
    s.walls(-8.5,5,-6,6,0.9,7.0)
    s.roof_gable(-8.5,5,-6,6,7.0,10.8,axis='u',over=0.4)
    s.roof_gable(-5,2,-6,6,7.0,10.4,axis='v',over=0.4)
    s.walls(5,9,-6,2,0.9,6.6)
    s.roof_gable(5,9,-6,2,6.6,9.6,axis='v',over=0.35)
    s.walls(-8.5,-3,-10,-6,0.9,6.2)
    s.roof_gable(-8.5,-3,-10,-6,6.2,8.8,axis='u',over=0.35)
    s.box(-8.5,7,6,8.6,0.9,1.3,mat='trim'); s.box(7,9.4,-2,8.6,0.9,1.3,mat='trim')
    # stage-5 fix: hipped wrap-around porch across facade + part east side
    s.roof_hip(-8.7,7.2,5.8,8.9,4.35,5.25,inset=1.5,over=0.18)
    s.roof_hip(6.8,9.6,-2.2,8.9,4.35,5.15,inset=1.35,over=0.18)
    # west segmental bay window, two stories
    s.cyl(-8.5,0,1.65,0.9,4.45,mat='wall',seg=14)
    s.cone(-8.5,0,1.95,4.45,5.25,mat='roof',seg=14)
    # glass-enclosed rear east room (porch-like roof), rear elevator shaft,
    # second-story rear sleeping porch over open rear entrance/stair
    s.walls(5,9,-9.6,-6,0.9,3.9,mat='accent')
    s.roof_hip(5,9,-9.6,-6,3.9,4.7,inset=1.7,over=0.25)
    s.walls(-9.6,-7.9,-11.6,-10,0.9,7.9); s.roof_gable(-9.6,-7.9,-11.6,-10,7.9,8.85,axis='v',over=0.2)
    s.walls(-3,3,-8.7,-6,4.7,6.85,mat='trim'); s.roof_hip(-3,3,-8.7,-6,6.85,7.7,inset=1.3,over=0.25)
    for u in (-2.7,0,2.7): s.column(u,-8.45,1.3,4.7,r=0.11)

        # openings/features

    W(((-8.5,6),(5,6)),[0.18,0.82],1.05,1.7,4.2); W(((-8.5,6),(5,6)),[0.18,0.5,0.82],1.0,4.9,6.7)
    W(((-8.5,6),(5,6)),[0.5],1.35,1.3,4.2,'door')
    for seg in [((9,-6),(9,2)),((-8.5,-6),(9,-6))]:
        W(seg,[0.28,0.72],1.0,1.8,4.2); W(seg,[0.28,0.72],1.0,4.9,6.7)
    W(((-8.5,-6),(-8.5,6)),[0.18,0.82],1.0,4.9,6.7)  # west upper, bay below centre
    W(((-10.15,-1.1),(-10.15,1.1)),[0.22,0.5,0.78],0.62,1.7,4.1)  # segmental bay lights
    W(((5,2),(9,2)),[0.5],1.0,4.9,6.4)
    # three-part multipaned foundation window, west, stone voussoirs/sill
    W(((-9,-1.6),(-9,1.6)),[0.2,0.5,0.8],0.72,0.22,0.82)
    s.seg((-9,-1.75),(-9,1.75),0.82,0.98,'trim',off=0.1)
    s.seg((-9,-1.75),(-9,1.75),0.08,0.22,'trim',off=0.1)
    # glass room mullions, sleeping-porch lights, rear entrance, shaft slit
    for u in (5.8,7,8.2): s.box(u-0.07,u+0.07,-9.68,-9.52,0.9,3.9,mat='trim')
    W(((-3,-8.7),(3,-8.7)),[0.25,0.5,0.75],0.95,5.1,6.55)
    W(((-3,-6),(3,-6)),[0.5],1.25,1.3,4.1,'door')
    W(((-9.6,-11.6),(-7.9,-11.6)),[0.5],0.55,5.6,7.2)

        # materials/refinement

    s.band(-8.5,5,-6,6,6.65,7.0,mat='trim',off=0.08)
    # coursed rough stone foundation distinguished (stage 5)
    s.band(-9,9,-7,7,0,0.9,mat='accent',off=0.06)
    for h in (0.3,0.6): s.band(-9,9,-7,7,h,h+0.08,mat='trim',off=0.09)
    # porch supports with flat-arched spans + balustrade, front and east
    for u in range(-8,8,2): s.column(u,8.35,1.3,4.35,r=0.11)
    for v in range(-2,9,2): s.column(9.25,v,1.3,4.35,r=0.11)
    for u in range(-7,8,2):
        W(((u-1,8.35),(u+1,8.35)),[0.5],1.85,3.35,4.35,'arch',mat='trim')
    for v in range(-1,9,2):
        W(((9.25,v-1),(9.25,v+1)),[0.5],1.85,3.35,4.35,'arch',mat='trim')
    s.rail(((-8.4,8.35),(7,8.35)),1.3,2.15,n=16)
    s.rail(((9.25,-1.9),(9.25,8.35)),1.3,2.15,n=11)
    # four distinct half-timbered gables (stage 5): front grid, west-main X,
    # west-rear verticals, east-extension diamond; west gable wood-shingled
    s.B.g.triangle('roof',P(s.T(-8.56,-6),7.0),P(s.T(-8.56,6),7.0),P(s.T(-8.56,0),10.8))
    def diag_front(x1,h1,x2,h2,v=6.0):
        s.B.poly(s.T(-5,v),s.T(2,v),0.5,7.0,
                 [((x1+1.5)/7,h1-0.08),((x2+1.5)/7,h2-0.08),
                  ((x2+1.5)/7,h2+0.08),((x1+1.5)/7,h1+0.08)],'accent',0.1)
    for du in (-2.4,-1.2,0,1.2,2.4):  # front gable (centre u=-1.5): grid
        top=10.4-3.4*abs(du)/3.5
        s.box(-1.5+du-0.09,-1.5+du+0.09,6.0,6.17,7.0,top-0.12,mat='accent')
    for h,half in ((7.9,2.55),(8.9,1.55)):
        s.box(-1.5-half,-1.5+half,6.0,6.17,h-0.09,h+0.09,mat='accent')
    for dv in (-3.6,0,3.6):  # west main gable: verticals over shingles
        top=10.8-3.8*abs(dv)/6
        s.box(-8.72,-8.56,dv-0.09,dv+0.09,7.0,top-0.12,mat='trim')
    s.box(-8.72,-8.56,-3.4,3.4,8.15,8.33,mat='trim')
    for du in (-1.4,0,1.4):  # west rear gable (u=-8.5 face, centre v=-8)
        top=8.8-2.6*abs(du)/2.75
        s.box(-8.66,-8.5,-8+du-0.09,-8+du+0.09,6.2,top-0.12,mat='accent')
    s.box(-8.66,-8.5,-9.9,-6.1,7.05,7.23,mat='accent')
    for du in (-1.2,0,1.2):  # east extension gable (v=2 face, centre u=7)
        top=9.6-3.0*abs(du)/2
        s.box(7+du-0.09,7+du+0.09,2.0,2.17,6.6,top-0.12,mat='accent')
    diag_front(5.9,7.6,7.0,8.9,v=2.0); diag_front(8.1,7.6,7.0,8.9,v=2.0)
    diag_front(5.9,7.6,7.0,6.75,v=2.0); diag_front(8.1,7.6,7.0,6.75,v=2.0)
    # craftsman stone chimney: broad, dark stone, corbeled cap
    s.chimney(-6.5,-4,8.0,11.3,w=1.35,mat='accent')
    s.box(-7.35,-5.65,-4.85,-3.15,10.75,11.05,mat='trim')
    s.steps(((-8.5,8.6),(5,8.6)),0.5,w=2.2,top=1.3,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m / total 10.8 m from two stories + steep gables photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
