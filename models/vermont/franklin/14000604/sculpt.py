#!/usr/bin/env python3
"""U.S. Inspection Station--East Richford, Vermont (14000604), Richford, Franklin County, VT.
Evidence: Colonial Revival inspection station: rectangular 2-story 5x2-bay brick main block, side gambrel roof, flanking 1-story 4-bay garage wings with hipped gable roofs (Section 7).
Evidence: Flat metal porte-cochere over two lanes; 12/12 windows with jack arches/marble keystones, brick quoins.
Evidence: Five gabled front dormers with 8/8 sash/lunettes, end chimneys; garage semicircular arches. Photos placeholder, Text photos/log.
Match: defensible weak match: candidate named US Customs 7.6m, plan main + wings matches. Chosen 33ed0622-ecb7-48db-9bda-4e2510ce8b40 score 32.4 dist 7.6m.
Footprint problem: merged main/garage/porte-cochere footprint; gambrel approximated by steep gable + dormers
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -70.0 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.20 HELD): true side gambrel profile, five lunette dormers with pilasters, solid semicircular-arch garage doors, porte-cochere poles, quoins/keystones."""
import sys
from pathlib import Path
REF="14000604"; NAME='U.S. Inspection Station--East Richford, Vermont'; GERS="33ed0622-ecb7-48db-9bda-4e2510ce8b40"
ANG=-70.0; EAVE=4.6; TOTAL=9.6
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-72.58778554, 45.01101132)
FOOTPRINTS=[
 {'gersId': '33ed0622-ecb7-48db-9bda-4e2510ce8b40', 'version': 2, 'outline': [[-72.5878966, 45.0112055], [-72.5880143, 45.0111754], [-72.5878294, 45.010814], [-72.587721, 45.0108418], [-72.587771, 45.0109397], [-72.5877499, 45.0109451], [-72.5877681, 45.0109807], [-72.5876132, 45.0110203], [-72.5876625, 45.0111167], [-72.5878294, 45.011074], [-72.5878966, 45.0112055]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000007e9b0f19a02552c086048c2e6f8146402405bb06a22552c086c20c326e814640262834ff9e2552c0632b685a62814640098b8a389d2552c003379c436381464062a2410a9e2552c031ddda78668146408caec1b19d2552c0964627a66681464074c817fe9d2552c08fb1c9d067814640ab2c65749b2552c0ca0bfa1c698146407aa52c439c2552c04078a3456c814640262834ff9e2552c0ffea71df6a8146407e9b0f19a02552c086048c2e6f814640",-72.58778554,45.01101132)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-7.7,3.7,-10.7,13.1,0,4.6)
    # side gambrel profile (v,h), front slope to -v
    prof=[(-10.9,4.6),(-8.2,7.6),(-4.6,9.3),(2.2,9.3),(8.6,7.6),(13.3,4.6)]
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad('roof',(T(-8.0,v0),h0),(T(4.0,v0),h0),(T(4.0,v1),h1),(T(-8.0,v1),h1))
    for u in (-7.7,3.7):
        for i in range(1,len(prof)-1):
            s.B.g.triangle('wall',P(T(u,prof[0][0]+0.2),4.6),P(T(u,prof[i][0]),prof[i][1]),P(T(u,prof[i+1][0]),prof[i+1][1]))
    s.walls(-23.2,-7.7,-10.7,-0.9,0,3.8)
    s.roof_hip(-23.2,-7.7,-10.7,-0.9,3.8,5.6,3.1)
    s.walls(3.7,19.3,-10.7,-1.6,0,3.8)
    s.roof_hip(3.7,19.3,-10.7,-1.6,3.8,5.6,2.9)
    W(((-7.7,-10.7),(3.7,-10.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,1.0,3.9,'rect')
    W(((3.7,13.1),(-7.7,13.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,1.0,3.9,'rect')
    W(((-7.7,13.1),(-7.7,-10.7)),[0.25, 0.75],1.15,1.0,3.9,'rect')
    W(((3.7,-10.7),(3.7,13.1)),[0.25, 0.75],1.15,1.0,3.9,'rect')
    W(((-23.2,-10.7),(-7.7,-10.7)),[0.125, 0.375, 0.625, 0.875],1.15,1.0,3.3,'rect')
    W(((-7.7,-0.9),(-23.2,-0.9)),[0.125, 0.375, 0.625, 0.875],1.15,1.0,3.3,'rect')
    W(((-23.2,-0.9),(-23.2,-10.7)),[0.25, 0.75],1.15,1.0,3.3,'rect')
    W(((-7.7,-10.7),(-7.7,-0.9)),[0.25, 0.75],1.15,1.0,3.3,'rect')
    W(((3.7,-10.7),(19.3,-10.7)),[0.125, 0.375, 0.625, 0.875],1.15,1.0,3.3,'rect')
    W(((19.3,-1.6),(3.7,-1.6)),[0.125, 0.375, 0.625, 0.875],1.15,1.0,3.3,'rect')
    W(((3.7,-1.6),(3.7,-10.7)),[0.25, 0.75],1.15,1.0,3.3,'rect')
    W(((19.3,-10.7),(19.3,-1.6)),[0.25, 0.75],1.15,1.0,3.3,'rect')
    s.win(((-7.7,-10.7),(3.7,-10.7)),0.5,1.25,0.25,2.85,'door')
    # flat metal porte-cochere on six poles
    s.box(-7.7,3.7,-13.7,-10.7,3.7,4.02,mat='roof'); s.box(-7.7,3.7,-13.82,-13.55,3.35,3.72,mat='trim')
    for u in (-7.2,-4.9,-2.6,-0.3,2.0,3.3): s.column(u,-13.35,0,3.7,r=0.13)
    # five gabled dormers, 8/8 sash + lunette, pilasters/entablature
    for u in (-5.7,-3.5,-1.3,0.9,3.0):
        s.dormer(u,-10.35,'S',4.55,w=1.45,h=2.05,depth=1.9)
        s.win(((u-0.72,-10.35),(u+0.72,-10.35)),0.5,0.9,4.95,6.55,'arch')
        for du in (-0.62,0.62): s.box(u+du-0.1,u+du+0.1,-10.55,-10.3,4.8,6.6,mat='trim')
        s.box(u-0.85,u+0.85,-10.58,-10.3,6.6,6.85,mat='trim')
    # solid garage doors in semicircular brick arches (stacked bands, no glazing)
    import math as _m
    for cx in (-15.5,11.5):
        for t in (0.18,0.42,0.66,0.9):
            u=cx-7.7+15.4*t
            s.box(u-1.45,u+1.45,-10.82,-10.62,0.05,1.9,mat='wall')
            s.box(u-1.22,u+1.22,-10.9,-10.7,0.1,1.9,mat='trim')
            for k in range(6):
                h0=1.9+k*0.22; hm=h0+0.11
                bw=2*_m.sqrt(max(0.05,1.45**2-(hm-1.9)**2)); s.box(u-bw/2,u+bw/2,-10.82,-10.62,h0,h0+0.22,mat='wall')
                if hm<3.15:
                    dw=2*_m.sqrt(max(0.05,1.22**2-(hm-1.9)**2)); s.box(u-dw/2,u+dw/2,-10.9,-10.7,h0,min(h0+0.22,3.15),mat='trim')
            for h in (0.7,1.3): s.box(u-1.22,u+1.22,-10.94,-10.88,h,h+0.05,mat='accent')
            s.box(u-0.16,u+0.16,-10.95,-10.6,3.15,3.62,mat='trim')  # marble keystone
    for u in (-7.0,3.0): s.chimney(u,1.2,7.6,9.4,w=0.9,mat='wall')
    s.band(-7.7,3.7,-10.7,13.1,4.25,4.6,mat='trim',off=0.09)
    for u,v in ((-7.7,-10.7),(3.7,-10.7)):  # brick quoins, front corners
        for k in range(4): s.box(u-0.32,u+0.32,v-0.32,v+0.32,0.35+k*1.05,0.85+k*1.05,mat='trim')
    for u in (-6.6,-4.35,-2.0,0.35,2.7):  # jack-arch keystones over 12/12 front windows
        s.box(u-0.15,u+0.15,-10.92,-10.62,3.95,4.38,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/ridge 8.4m; Overture height 5.3m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
