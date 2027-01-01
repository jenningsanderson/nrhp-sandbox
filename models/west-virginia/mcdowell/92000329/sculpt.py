#!/usr/bin/env python3
"""Carter Coal Company Store (Jct. of WV 16 and Co. Rt. 12/8, Caretta).
Evidence: c.1912 one-story brick company store, T-plan stone foundation spread to L by wood-frame shed wings (west wing full depth, east half), intersecting gabled roof extending over wings to unify facade, recessed center entry with display windows and transoms across facade, geometric half-timber design in front gable, brick facade facing. Section 7 + Photos viewed (long gabled facade, display windows).
MATCH: Top candidate score 64.6, exact name, dist 0.4 m, 566.4 m2; footprint includes wings/platform. Accepted, flagged merged/oversize.
Frame u at -4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="92000329"; NAME='Carter Coal Company Store'; GERS="99f7cb7a-d399-4ae1-ba26-153e4800f509"
ANG=-4; EAVE=4.6; TOTAL=8.2
WALL=[0.62, 0.42, 0.32, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-81.674414825, 37.333888525)
FOOTPRINTS=[
 {'gersId': '99f7cb7a-d399-4ae1-ba26-153e4800f509', 'version': 2, 'outline': [[-81.6742092, 37.3339618], [-81.674534, 37.3340415], [-81.6745964, 37.3338808], [-81.674522, 37.3338626], [-81.6745323, 37.333836], [-81.6743538, 37.3337922], [-81.6743214, 37.3338755], [-81.6742495, 37.3338578], [-81.6742092, 37.3339618]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("01030000000100000009000000642a583e266b54c0808ea042bfaa42409082a7902b6b54c0de0033dfc1aa4240f5ff60962c6b54c09461269bbcaa4240ae9b525e2b6b54c0c42d7a02bcaa42401f2686892b6b54c01d1d5723bbaa4240bc3bd79c286b54c07754ebb3b9aa42408cfff114286b54c0c3b7b06ebcaa42400af65fe7266b54c0db4136dabbaa4240642a583e266b54c0808ea042bfaa4240",-81.674414825,37.333888525)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-8,8,-9,7,0,4.6)
    # stage-5 fix: wood-frame/weatherboard shed wings (trim mat), west wing
    # full depth, east wing half depth; brick is only the facade facing
    s.walls(-16,-8,-9,7,0,4.6,mat='trim')
    s.walls(8,15,-2,7,0,4.6,mat='trim')
    s.seg((-16,7),(15,7),0,4.6,'wall',off=0.045)  # brick facade facing
    for h in (0.85,1.55,2.25,2.95,3.65):  # weatherboard courses on wing sides
        s.seg((-16,-9),(-16,7),h,h+0.09,'accent',off=0.04)
        s.seg((15,-2),(15,7),h,h+0.09,'accent',off=0.04)
        s.seg((-16,-9),(-8,-9),h,h+0.09,'accent',off=0.04)
        s.seg((8,-2),(15,-2),h,h+0.09,'accent',off=0.04)
    # one gabled roof extending smoothly over the wings to unify the facade:
    # two continuous planes, ridge over the centre, eaves at the wing ends
    s.B.roof_quad('roof',(s.T(-16.5,-9.5),4.55),(s.T(-16.5,7.5),4.55),
                  (s.T(0,7.5),8.2),(s.T(0,-9.5),8.2))
    s.B.roof_quad('roof',(s.T(15.5,-2.5),4.55),(s.T(15.5,7.5),4.55),
                  (s.T(0,7.5),8.2),(s.T(0,-2.5),8.2))
    s.B.roof_quad('roof',(s.T(8.5,-9.5),6.35),(s.T(8.5,-2.5),6.35),
                  (s.T(0,-2.5),8.2),(s.T(0,-9.5),8.2))  # centre slope behind east wing
    s.B.g.triangle('wall',P(s.T(-16,7),4.6),P(s.T(15,7),4.6),P(s.T(0,7),8.2))  # front gable
    s.B.g.triangle('wall',P(s.T(-16,-9),4.6),P(s.T(0,-9),8.2),P(s.T(-8,-9),4.6))
    s.walls(-5,5,-14,-9,0,4.4)
    s.roof_gable(-5,5,-14,-9,4.4,7.2,axis='u',over=0.4)

        # openings/features

    # display windows across the facade with transoms (stage 5)
    W(((-16,7),(15,7)),[0.10,0.24,0.38,0.62,0.76,0.90],2.7,0.8,3.05)
    W(((-16,7),(15,7)),[0.10,0.24,0.38,0.62,0.76,0.90],2.7,3.2,3.9)
    # recessed centre entry
    s.box(-2.1,-1.75,6.1,7.05,0,4.0,mat='wall'); s.box(1.75,2.1,6.1,7.05,0,4.0,mat='wall')
    s.box(-2.1,2.1,6.1,7.05,3.95,4.25,mat='trim')
    W(((-1.75,6.15),(1.75,6.15)),[0.5],1.9,0,3.55,'door')
    for seg in [((-16,-9),(-16,7)),((15,-2),(15,7)),((-5,-14),(5,-14))]:
        W(seg,[0.3,0.7],1.2,1.2,3.7)

        # materials/refinement

    s.band(-16,15,-9,7,4.25,4.6,mat='trim',off=0.08)
    s.band(-16,15,-9,7,0,0.7,mat='accent',off=0.07)  # T-plan stone foundation
    # geometric half-timber design in the front gable, modelled properly:
    # verticals + horizontals following the gable, X diagonals, centre diamond
    def timber(x1,h1,x2,h2):
        s.B.poly(s.T(-16,7),s.T(15,7),0.5,31.0,
                 [(x1/31,h1-0.09),(x2/31,h2-0.09),(x2/31,h2+0.09),(x1/31,h1+0.09)],
                 'accent',0.1)
    for u in (-12,-8,-4,0,4,8,12):
        top=8.2-3.6*abs(u)/15.5
        s.box(u-0.13,u+0.13,7.0,7.18,4.6,top-0.15,mat='accent')
    for h,half in ((5.55,11.4),(6.55,7.1)):
        s.box(-half,half,7.0,7.18,h-0.12,h+0.12,mat='accent')
    timber(-11.4,5.55,-7.1,6.55); timber(-7.1,5.55,-11.4,6.55)
    timber(7.1,5.55,11.4,6.55); timber(11.4,5.55,7.1,6.55)
    timber(-2.6,6.55,0,7.75); timber(0,7.75,2.6,6.55)
    timber(-2.6,6.55,0,5.55); timber(0,5.55,2.6,6.55)
    s.box(-16,15,7,8.6,0,0.45,mat='trim')
    # undocumented chimney removed (stage 5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m / total 8.2 m gable from one tall story + photo gable proportion; Overture height 3.59 m is eave-like only.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
