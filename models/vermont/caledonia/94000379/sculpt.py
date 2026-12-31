#!/usr/bin/env python3
"""Benoit Apartment House--76 Pearl Street (94000379), St. Johnsbury, Caledonia County, VT.
Evidence: Northern Benoit house c.1900, 2.5-story eaves-front clapboard Queen Anne with 2.5-story wing, three apartments, brick foundation, asphalt roof, interior chimney, shed dormer (Section 7).
Evidence: Twin polygonal 2-story bay windows with faceted hip roofs continued as bayed dormers flank centre entrance and 2-story polygonal Queen Anne porch (turned columns, spindle valence, panelled balustrade); wing with matching porch.
Evidence: Pair assignment: 76 is northern house; chosen named 'Benoit Apartments' decc155d is northern footprint. NRHP point for 76 falls 49.8m south near small eb034d23, rejected.
Match: reassigned pair: chosen named decc155d (northern, name convergence); nearest eb034d23 (81m2, too small for 2.5-story winged house) rejected. Chosen decc155d-ffa9-4f0e-a54c-f2df581c79fd score 15.5 dist 49.8m.
Footprint problem: pair identity assumptive (see 74 Pearl); footprint L-notch is wing/porch zone, bays modelled as projections
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="94000379"; NAME='Benoit Apartment House--76 Pearl Street'; GERS="decc155d-ffa9-4f0e-a54c-f2df581c79fd"
ANG=80.5; EAVE=7.4; TOTAL=10.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.01676626666666, 44.41990963333333)
FOOTPRINTS=[
 {'gersId': 'decc155d-ffa9-4f0e-a54c-f2df581c79fd', 'version': 2, 'outline': [[-72.0168454, 44.4198439], [-72.0167716, 44.4198351], [-72.0167582, 44.4198928], [-72.0167194, 44.4198882], [-72.0166952, 44.4199922], [-72.0168078, 44.4200056], [-72.0168454, 44.4198439]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000a285bafe130152c069f6e571bd3546401a6030c9120152c0401b1428bd354640263cfc90120152c0b6e9190cbf3546405c0d3fee110152c0f87c83e5be3546400380be88110152c09dc9ed4dc235464055d40561130152c0851156bec2354640a285bafe130152c069f6e571bd354640",-72.01676626666666,44.41990963333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # stage-5 helpers (explicit local primitives; dimensions at call sites)
    def panel(seg,t,w,h0,h1,mat='accent',off=0.10):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def shutters(seg,ts,w,h0,h1):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**.5
        for t in ts:
            for d in (-(w/2+0.30),(w/2+0.30)): panel(seg,t+d/L,0.44,h0,h1)
    def gambrel(u0,u1,v0,v1,eave,mid,ridge,inset):
        prof=[(v0-0.3,eave),(v0+inset,mid),((v0+v1)/2,ridge),(v1-inset,mid),(v1+0.3,eave)]
        for (va,ha),(vb,hb) in zip(prof,prof[1:]):
            s.B.roof_quad('roof',(s.T(u0-0.3,va),ha),(s.T(u1+0.3,va),ha),(s.T(u1+0.3,vb),hb),(s.T(u0-0.3,vb),hb))
        for u in (u0,u1):
            for i in range(1,len(prof)-1):
                s.B.g.triangle('wall',P(s.T(u,prof[0][0]+0.3),eave),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
    def mansard(u0,u1,v0,v1,eave,top,inset):
        stages=[(eave,0.0),((eave+top)/2,inset*0.38),(top,inset)]
        for (ha,ia),(hb,ib) in zip(stages,stages[1:]):
            A=[(u0+ia,v0+ia),(u1-ia,v0+ia),(u1-ia,v1-ia),(u0+ia,v1-ia)]
            B=[(u0+ib,v0+ib),(u1-ib,v0+ib),(u1-ib,v1-ib),(u0+ib,v1-ib)]
            for k in range(4):
                s.B.roof_quad('roof',(s.T(*A[k]),ha),(s.T(*A[(k+1)%4]),ha),(s.T(*B[(k+1)%4]),hb),(s.T(*B[k]),hb))
        s.box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.08,top,mat='roof')
    # stage-1 massing/footprint lock
    s.walls(-8.2,9.9,-4.1,5.0,0,7.4)
    s.roof_gable(-8.2,9.9,-4.1,5.0,7.4,10.4,axis='u')
    # stage-2 identity/openings
    W(((-8.2,-4.1),(9.9,-4.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.3)
    W(((9.9,5.0),(-8.2,5.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.3)
    W(((-8.2,5.0),(-8.2,-4.1)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((9.9,-4.1),(9.9,5.0)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((-8.2,-4.1),(9.9,-4.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.8)
    W(((9.9,5.0),(-8.2,5.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.8)
    W(((-8.2,5.0),(-8.2,-4.1)),[0.167, 0.5, 0.833],1.05,4.4,6.8)
    W(((9.9,-4.1),(9.9,5.0)),[0.167, 0.5, 0.833],1.05,4.4,6.8)
    s.win(((9.9,-4.1),(9.9,5.0)),0.5,1.25,0.25,2.85,'door')
    for v in (-2.6,2.8):  # twin polygonal 2-story bays, faceted hips, bayed dormers
        s.prism([(9.9,v-1.35),(10.9,v-1.35),(11.55,v-0.65),(11.55,v+0.65),(10.9,v+1.35),(9.9,v+1.35)],0,7.1,mat='wall')
        for h0,h1 in [(1.1,3.3),(4.4,6.8)]:
            s.win(((11.55,v-0.65),(11.55,v+0.65)),0.5,1.0,h0,h1)
            s.win(((10.9,v-1.35),(11.55,v-0.65)),0.5,0.62,h0,h1)
            s.win(((11.55,v+0.65),(10.9,v+1.35)),0.5,0.62,h0,h1)
        s.prism([(10.05,v-1.1),(10.85,v-1.1),(11.3,v-0.5),(11.3,v+0.5),(10.85,v+1.1),(10.05,v+1.1)],7.1,7.85,mat='roof',cap='roof')
        s.prism([(10.2,v-0.85),(10.8,v-0.85),(11.15,v-0.35),(11.15,v+0.35),(10.8,v+0.85),(10.2,v+0.85)],7.85,9.15,mat='wall')
        s.win(((11.15,v-0.35),(11.15,v+0.35)),0.5,0.55,8.05,8.95)
        s.pyramid(10.65,v,0.62,0.95,9.15,9.95)
    for lvl in (0,3.4):  # 2-story polygonal Queen Anne porch
        s.prism([(9.9,-1.25),(11.0,-1.25),(11.75,-0.55),(11.75,0.75),(11.0,1.45),(9.9,1.45)],lvl,lvl+0.32,mat='trim')
        s.prism([(9.9,-1.25),(11.0,-1.25),(11.75,-0.55),(11.75,0.75),(11.0,1.45),(9.9,1.45)],lvl+2.72,lvl+3.1,mat='trim')
        for u,v in [(11.55,-0.85),(11.72,0.1),(11.55,1.05),(10.9,-1.15),(10.9,1.35)]:
            s.column(u,v,lvl+0.32,lvl+3.1,r=0.11)  # turned columns
        s.rail(((11.75,-0.55),(11.75,0.75)),lvl+0.45,lvl+1.3,n=5)  # panelled balustrade
        s.rail(((11.75,-0.55),(11.75,0.75)),lvl+2.28,lvl+2.72,n=9)  # spindle valence
    s.roof_hip(9.9,11.75,-1.25,1.45,6.5,7.35,0.85,over=0.25)
    # stage-3 materials/refinement
    s.chimney(0,0.4,9.4,11.2,w=0.75,mat='roof')
    s.band(-8.2,9.9,-4.1,5.0,7.0,7.4,mat='trim',off=0.1)
    s.dormer(-4.0,4.4,'N',7.8,w=1.6,h=1.5,depth=1.6)
    s.steps(((9.9,-4.1),(9.9,5.0)),0.5,w=1.9,top=0.45,n=3)

    # stage-5 fix: polygonal bays/porch rebuilt above; wing porch + foundation/cornerboards
    s.box(-8.2,-5.6,5.0,6.8,0,0.35,mat='trim'); s.roof_hip(-8.2,-5.6,5.0,6.8,3.1,3.9,0.85,over=0.22)  # wing porch
    for u in (-7.9,-6.9,-5.9): s.column(u,6.55,0.35,3.1,r=0.11)
    s.rail(((-8.2,6.8),(-5.6,6.8)),0.45,1.25,n=6)
    s.band(-8.2,9.9,-4.1,5.0,0,0.6,mat='roof',off=0.08)  # brick foundation
    for u in (-8.2,9.9):
        for v in (-4.1,5.0): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,7.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/ridge 10.4m; Overture height 7.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
